"""Create a small internal CA and TLS material for AleFrontier services.

Keep the CA private key on the laptop.  The PC creates its own private key and
CSR; only that public CSR is copied to the laptop for signing.
"""

import argparse
import ipaddress
from datetime import UTC, datetime, timedelta
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID


def _new_path(directory: Path, filename: str) -> Path:
    path = directory / filename
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite {path}")
    directory.mkdir(parents=True, exist_ok=True)
    return path


def _write_private_key(path: Path, key) -> None:
    path.write_bytes(key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ))


def _read_ca(directory: Path):
    key = serialization.load_pem_private_key((directory / "ca.key.pem").read_bytes(), password=None)
    cert = x509.load_pem_x509_certificate((directory / "ca.cert.pem").read_bytes())
    return key, cert


def _validity():
    now = datetime.now(UTC)
    return now - timedelta(minutes=5), now + timedelta(days=825)


def init_ca(args):
    directory = Path(args.ca_dir)
    key_path, cert_path = _new_path(directory, "ca.key.pem"), _new_path(directory, "ca.cert.pem")
    key = ec.generate_private_key(ec.SECP256R1())
    now = datetime.now(UTC)
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "AleFrontier Internal CA")])
    cert = (x509.CertificateBuilder().subject_name(subject).issuer_name(subject).public_key(key.public_key())
            .serial_number(x509.random_serial_number()).not_valid_before(now - timedelta(minutes=5))
            .not_valid_after(now + timedelta(days=3650))
            .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()), critical=False)
            .add_extension(x509.KeyUsage(digital_signature=False, key_cert_sign=True, crl_sign=True,
                                         key_encipherment=False, content_commitment=False,
                                         data_encipherment=False, key_agreement=False,
                                         encipher_only=False, decipher_only=False), critical=True)
            .sign(key, hashes.SHA256()))
    _write_private_key(key_path, key)
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    print(f"Created CA certificate: {cert_path}")
    print("Keep ca.key.pem on the laptop; do not copy it to the PC.")


def _server_cert(ca_key, ca_cert, public_key, subject, san_ips):
    before, after = _validity()
    return (x509.CertificateBuilder().subject_name(subject).issuer_name(ca_cert.subject).public_key(public_key)
            .serial_number(x509.random_serial_number()).not_valid_before(before).not_valid_after(after)
            .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(public_key), critical=False)
            .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_key.public_key()), critical=False)
            .add_extension(x509.KeyUsage(digital_signature=True, key_encipherment=True, key_cert_sign=False,
                                         crl_sign=False, content_commitment=False, data_encipherment=False,
                                         key_agreement=True, encipher_only=False, decipher_only=False), critical=True)
            .add_extension(x509.ExtendedKeyUsage([x509.oid.ExtendedKeyUsageOID.SERVER_AUTH]), critical=False)
            .add_extension(x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address(ip)) for ip in san_ips]), critical=False)
            .sign(ca_key, hashes.SHA256()))


def issue_local(args):
    directory, ca_dir = Path(args.out_dir), Path(args.ca_dir)
    key_path, cert_path = _new_path(directory, f"{args.name}.key.pem"), _new_path(directory, f"{args.name}.cert.pem")
    ca_key, ca_cert = _read_ca(ca_dir)
    key = ec.generate_private_key(ec.SECP256R1())
    cert = _server_cert(ca_key, ca_cert, key.public_key(), x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, args.name)]), args.san_ip)
    _write_private_key(key_path, key)
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    print(f"Created {cert_path} and its private key. The CA certificate is {ca_dir / 'ca.cert.pem'}.")


def create_csr(args):
    directory = Path(args.out_dir)
    key_path, csr_path = _new_path(directory, f"{args.name}.key.pem"), _new_path(directory, f"{args.name}.csr.pem")
    key = ec.generate_private_key(ec.SECP256R1())
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, args.name)])
    csr = (x509.CertificateSigningRequestBuilder().subject_name(subject)
           .add_extension(x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address(ip)) for ip in args.san_ip]), critical=False)
           .sign(key, hashes.SHA256()))
    _write_private_key(key_path, key)
    csr_path.write_bytes(csr.public_bytes(serialization.Encoding.PEM))
    print(f"Created {csr_path}. Copy only this CSR to the laptop; keep {key_path} on this PC.")


def sign_csr(args):
    ca_key, ca_cert = _read_ca(Path(args.ca_dir))
    csr = x509.load_pem_x509_csr(Path(args.csr).read_bytes())
    san = csr.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
    ips = [str(value.value) for value in san if isinstance(value, x509.IPAddress)]
    if not ips:
        raise ValueError("CSR has no IP subject alternative name")
    cert = _server_cert(ca_key, ca_cert, csr.public_key(), csr.subject, ips)
    output = Path(args.out)
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite {output}")
    output.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    print(f"Created signed certificate: {output}")


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(required=True)
    ca = commands.add_parser("init-ca"); ca.add_argument("--ca-dir", required=True); ca.set_defaults(func=init_ca)
    issue = commands.add_parser("issue-local"); issue.add_argument("--ca-dir", required=True); issue.add_argument("--out-dir", required=True); issue.add_argument("--name", required=True); issue.add_argument("--san-ip", action="append", required=True); issue.set_defaults(func=issue_local)
    csr = commands.add_parser("create-csr"); csr.add_argument("--out-dir", required=True); csr.add_argument("--name", required=True); csr.add_argument("--san-ip", action="append", required=True); csr.set_defaults(func=create_csr)
    sign = commands.add_parser("sign-csr"); sign.add_argument("--ca-dir", required=True); sign.add_argument("--csr", required=True); sign.add_argument("--out", required=True); sign.set_defaults(func=sign_csr)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
