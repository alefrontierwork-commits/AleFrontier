Add-Type -AssemblyName System.Drawing

$output = Join-Path $PSScriptRoot 'ai-model-parameters-7b-70b-vs-tokens-thumbnail-v2.png'
$bitmap = [System.Drawing.Bitmap]::new(1672, 941)
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)
$black = [System.Drawing.Color]::FromArgb(16, 20, 24)
$white = [System.Drawing.Brushes]::White
$ink = [System.Drawing.SolidBrush]::new($black)
$pen = [System.Drawing.Pen]::new($black, 8)
$format = [System.Drawing.StringFormat]::new()
$format.Alignment = [System.Drawing.StringAlignment]::Center
$format.LineAlignment = [System.Drawing.StringAlignment]::Center

try {
    $graphics.Clear([System.Drawing.Color]::White)
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit

    $nodes = @(
        @(836, 190), @(686, 250), @(986, 250),
        @(836, 310), @(686, 370), @(986, 370), @(836, 430)
    )
    $edges = @(
        @(0, 1), @(0, 2), @(0, 3),
        @(1, 3), @(1, 5), @(1, 6),
        @(2, 3), @(2, 4), @(2, 6),
        @(3, 4), @(3, 5), @(3, 6),
        @(4, 6), @(5, 6)
    )
    foreach ($edge in $edges) {
        $a = $nodes[$edge[0]]
        $b = $nodes[$edge[1]]
        $graphics.DrawLine($pen, $a[0], $a[1], $b[0], $b[1])
    }
    foreach ($node in $nodes) {
        $graphics.FillEllipse($white, $node[0] - 27, $node[1] - 27, 54, 54)
        $graphics.DrawEllipse($pen, $node[0] - 27, $node[1] - 27, 54, 54)
    }

    $lines = @(
        @{ Text = 'AI 모델 파라미터 수란?'; Top = 495; Height = 138; MaxWidth = 1480; Size = 110 },
        @{ Text = '7B·70B와 토큰 수가 다른 이유'; Top = 655; Height = 126; MaxWidth = 1530; Size = 99 }
    )
    foreach ($line in $lines) {
        $size = $line.Size
        do {
            $font = [System.Drawing.Font]::new('Malgun Gothic', $size, [System.Drawing.FontStyle]::Bold, [System.Drawing.GraphicsUnit]::Pixel)
            $width = $graphics.MeasureString($line.Text, $font).Width
            if ($width -gt $line.MaxWidth) {
                $font.Dispose()
                $size -= 2
            }
        } while ($width -gt $line.MaxWidth)
        try {
            $box = [System.Drawing.RectangleF]::new(70, $line.Top, 1532, $line.Height)
            $graphics.DrawString($line.Text, $font, $ink, $box, $format)
        }
        finally {
            $font.Dispose()
        }
    }

    $bitmap.Save($output, [System.Drawing.Imaging.ImageFormat]::Png)
    Write-Output $output
}
finally {
    $format.Dispose()
    $pen.Dispose()
    $ink.Dispose()
    $graphics.Dispose()
    $bitmap.Dispose()
}
