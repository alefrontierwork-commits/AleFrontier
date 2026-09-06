const leads = [
  { id: 'L004', owner: 'jun', tier: 'P0', score: 46, pipeline: 120000, reason: 'Intent 16 + fit 15 + value 15', action: 'Contact today: a high-value opportunity is confirmed.' },
  { id: 'L001', owner: 'mina', tier: 'P0', score: 43, pipeline: 0, reason: 'Intent 28 + fit 15 + value 0', action: 'Contact today: strong purchase-intent signals.' },
  { id: 'L002', owner: 'jun', tier: 'P1', score: 28, pipeline: 45000, reason: 'Intent 12 + fit 8 + value 8', action: 'Review context before the next outreach.' },
  { id: 'L003', owner: 'mina', tier: 'P2', score: 7, pipeline: 0, reason: 'Intent 4 + fit 3 + value 0', action: 'Review context before the next outreach.' }
];

const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'KRW', maximumFractionDigits: 0 });
const filter = document.querySelector('#owner-filter');
const table = document.querySelector('#lead-table');

function render() {
  const selected = filter.value;
  const visible = selected === 'all' ? leads : leads.filter((lead) => lead.owner === selected);
  table.innerHTML = visible.map((lead) => `
    <tr><td><span class="tier ${lead.tier.toLowerCase()}">${lead.tier}</span></td><td><strong>${lead.id}</strong><br><span class="reason">Score ${lead.score}</span></td><td>${lead.owner}</td><td class="reason">${lead.reason}</td><td>${lead.action}</td></tr>
  `).join('');
}

const owners = [...new Set(leads.map((lead) => lead.owner))];
filter.insertAdjacentHTML('beforeend', owners.map((owner) => `<option value="${owner}">${owner}</option>`).join(''));
document.querySelector('#lead-count').textContent = leads.length;
document.querySelector('#p0-count').textContent = leads.filter((lead) => lead.tier === 'P0').length;
document.querySelector('#pipeline').textContent = currency.format(leads.reduce((sum, lead) => sum + lead.pipeline, 0));
filter.addEventListener('change', render);
render();
