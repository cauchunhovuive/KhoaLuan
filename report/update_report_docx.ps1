param(
  [string]$SourceDocx = 'D:\KhoaLuan\BAO_CAO_KLTN.docx',
  [string]$OutputDocx = 'D:\KhoaLuan\BAO_CAO_KLTN_TOAN_HE_THONG.docx',
  [string]$SourceDir = 'D:\KhoaLuan\report\src'
)

Add-Type -AssemblyName System.IO.Compression.FileSystem
Add-Type -AssemblyName System.IO.Compression
$ErrorActionPreference = 'Stop'
Copy-Item -LiteralPath $SourceDocx -Destination $OutputDocx -Force
$zip = [System.IO.Compression.ZipFile]::Open($OutputDocx, [System.IO.Compression.ZipArchiveMode]::Update)
try {
  $entry = $zip.GetEntry('word/document.xml')
  $reader = [System.IO.StreamReader]::new($entry.Open(), [System.Text.Encoding]::UTF8)
  [xml]$xml = $reader.ReadToEnd()
  $reader.Dispose()
  $ns = [System.Xml.XmlNamespaceManager]::new($xml.NameTable)
  $ns.AddNamespace('w', 'http://schemas.openxmlformats.org/wordprocessingml/2006/main')
  $body = $xml.SelectSingleNode('//w:body', $ns)

  function ParaText($p) {
    return (($p.SelectNodes('.//w:t', $script:ns) | ForEach-Object { $_.InnerText }) -join '')
  }
  function CleanMd([string]$s) {
    return ($s -replace '\*\*(.*?)\*\*', '$1' -replace '`([^`]*)`', '$1')
  }
  function SetPara([System.Xml.XmlElement]$p, [string]$value, [bool]$bullet = $false) {
    $texts = @($p.SelectNodes('.//w:t', $script:ns))
    if ($texts.Count -eq 0) { return }
    $start = 0
    if ($bullet -and $texts.Count -gt 1) { $start = 1 }
    $value = CleanMd $value
    $match = [regex]::Match($value, '^\*\*(.+?)\*\*\s*(.*)$')
    if ($match.Success -and $texts.Count -gt ($start + 1)) {
      $texts[$start].InnerText = $match.Groups[1].Value
      $texts[$start + 1].InnerText = $match.Groups[2].Value
      for ($j = $start + 2; $j -lt $texts.Count; $j++) { $texts[$j].InnerText = '' }
    } else {
      $texts[$start].InnerText = $value
      for ($j = $start + 1; $j -lt $texts.Count; $j++) { $texts[$j].InnerText = '' }
    }
  }
  function SetCell([System.Xml.XmlElement]$cell, [string]$value) {
    $p = $cell.SelectSingleNode('./w:p', $script:ns)
    if ($p) { SetPara $p $value $false }
  }
  function ReadMarkdown([string]$path, [bool]$includeTables = $false) {
    $paragraphs = [System.Collections.Generic.List[object]]::new()
    $tables = [System.Collections.Generic.List[object]]::new()
    $lines = Get-Content -LiteralPath $path -Encoding UTF8
    for ($i = 0; $i -lt $lines.Count; $i++) {
      $line = $lines[$i].Trim()
      if (-not $line) { continue }
      if ($includeTables -and $line.StartsWith('|')) {
        $rows = [System.Collections.Generic.List[object]]::new()
        while ($i -lt $lines.Count -and $lines[$i].Trim().StartsWith('|')) {
          $raw = $lines[$i].Trim().Trim('|')
          $cells = @($raw.Split('|') | ForEach-Object { $_.Trim() })
          if (-not (($cells | Where-Object { $_ -match '^:?-{2,}:?$' }).Count -eq $cells.Count)) { $rows.Add($cells) }
          $i++
        }
        $i--
        $tables.Add($rows)
        continue
      }
      if ($line.StartsWith('```')) { continue }
      if ($line.StartsWith('### ')) { $paragraphs.Add(@{ text=$line.Substring(4); bullet=$false }) }
      elseif ($line.StartsWith('## ')) { $paragraphs.Add(@{ text=$line.Substring(3); bullet=$false }) }
      elseif ($line.StartsWith('# ')) { $paragraphs.Add(@{ text=$line.Substring(2); bullet=$false }) }
      elseif ($line.StartsWith('- ')) { $paragraphs.Add(@{ text=$line.Substring(2); bullet=$true }) }
      elseif ($line.StartsWith('!cap ')) { $paragraphs.Add(@{ text=$line.Substring(5); bullet=$false }) }
      elseif (-not $line.StartsWith('> ')) { $paragraphs.Add(@{ text=$line; bullet=$false }) }
    }
    return @{ paragraphs=$paragraphs; tables=$tables }
  }
  function ChildIndex([string]$prefix) {
    for ($i=0; $i -lt $body.ChildNodes.Count; $i++) {
      $node = $body.ChildNodes[$i]
      if ($node.LocalName -eq 'p' -and (ParaText $node).StartsWith($prefix)) { return $i }
    }
    return -1
  }

  # Rewrite Chapter 6 from the updated source while retaining paragraph and table styles.
  $start = ChildIndex 'CHƯƠNG 6.'
  $end = ChildIndex 'CHƯƠNG 7.'
  $chapter6 = ReadMarkdown (Join-Path $SourceDir 'ch6.md') $true
  $pNodes = [System.Collections.Generic.List[System.Xml.XmlElement]]::new()
  $tNodes = [System.Collections.Generic.List[System.Xml.XmlElement]]::new()
  for ($i=$start; $i -lt $end; $i++) {
    $n = $body.ChildNodes[$i]
    if ($n.LocalName -eq 'p' -and (ParaText $n).Trim()) { $pNodes.Add($n) }
    elseif ($n.LocalName -eq 'tbl') { $tNodes.Add($n) }
  }
  if ($pNodes.Count -ne $chapter6.paragraphs.Count) { throw "Chapter 6 paragraph count mismatch: docx=$($pNodes.Count), source=$($chapter6.paragraphs.Count)" }
  if ($tNodes.Count -ne $chapter6.tables.Count) { throw "Chapter 6 table count mismatch: docx=$($tNodes.Count), source=$($chapter6.tables.Count)" }
  for ($i=0; $i -lt $pNodes.Count; $i++) { SetPara $pNodes[$i] $chapter6.paragraphs[$i].text $chapter6.paragraphs[$i].bullet }
  for ($ti=0; $ti -lt $tNodes.Count; $ti++) {
    $data = $chapter6.tables[$ti]
    $rows = @($tNodes[$ti].SelectNodes('./w:tr', $ns))
    while ($rows.Count -lt $data.Count) {
      $clone = $rows[$rows.Count - 1].CloneNode($true)
      [void]$tNodes[$ti].AppendChild($clone)
      $rows = @($tNodes[$ti].SelectNodes('./w:tr', $ns))
    }
    while ($rows.Count -gt $data.Count) {
      [void]$tNodes[$ti].RemoveChild($rows[$rows.Count - 1])
      $rows = @($tNodes[$ti].SelectNodes('./w:tr', $ns))
    }
    for ($ri=0; $ri -lt $rows.Count; $ri++) {
      $cells = @($rows[$ri].SelectNodes('./w:tc', $ns))
      if ($cells.Count -ne $data[$ri].Count) { throw "Chapter 6 table $ti column count mismatch at row $ri." }
      for ($ci=0; $ci -lt $cells.Count; $ci++) { SetCell $cells[$ci] $data[$ri][$ci] }
    }
  }

  # Replace the title/market introduction and payment scope in Chapter 1.
  $ch1 = Get-Content -LiteralPath (Join-Path $SourceDir 'ch1.md') -Encoding UTF8
  $intro = ''
  $inIntro = $false
  foreach ($line in $ch1) {
    if ($line.StartsWith('## 1.1.')) { $inIntro = $true; continue }
    if ($inIntro -and $line.Trim()) { $intro = $line.Trim(); break }
  }
  foreach ($p in $body.SelectNodes('./w:p', $ns)) {
    $t = ParaText $p
    if ($t.StartsWith('Thương mại điện tử đã trở thành')) { SetPara $p $intro $false }
    elseif ($t -match 'Thanh toán ở mức mô phỏng') {
      $replacement = ($ch1 | Where-Object { $_ -match 'Tích hợp API tạo yêu cầu thanh toán' } | Select-Object -First 1).TrimStart('- ')
      SetPara $p $replacement $true
    }
  }

  # Align in-text citation numbers and technical statements in Chapter 2.
  $s2 = ChildIndex 'CHƯƠNG 2.'
  $e2 = ChildIndex 'CHƯƠNG 3.'
  for ($i=$s2; $i -lt $e2; $i++) {
    $p = $body.ChildNodes[$i]
    if ($p.LocalName -ne 'p') { continue }
    $t = ParaText $p
    if ($t.StartsWith('Theo Martin Fowler')) { SetPara $p ($t.Replace('[3]','[5]')) }
    elseif ($t.StartsWith('Node.js là')) { SetPara $p ($t.Replace('[4]','[6]')) }
    elseif ($t.StartsWith('Express.js là')) { SetPara $p ($t.Replace('[5]','[7]')) }
    elseif ($t.StartsWith('React là')) { SetPara $p ($t.Replace('[6]','[8]')) }
    elseif (($t.StartsWith('FastAPI là') -or $t.StartsWith('Dịch vụ FastAPI')) -and $t -notmatch '\[13\]') { SetPara $p ($t + ' [13].') }
    elseif ($t.StartsWith('PostgreSQL là')) { SetPara $p ($t.Replace('nâng cao.','nâng cao [11].')) }
    elseif ($t.StartsWith('Prisma là')) { SetPara $p ($t.Replace('[11]','[10]')) }
    elseif ($t.StartsWith('Docker là')) { SetPara $p ($t.Replace('[9]','[15]')) }
    elseif ($t.StartsWith('RFM là phương pháp') -or $t.StartsWith('Ba chỉ số này')) { SetPara $p ($t.Replace('[13]','[2]')) }
    elseif ($t.StartsWith('Đề tài chọn hướng kết hợp')) { SetPara $p ($t + ' [1].') }
    elseif ($t.StartsWith('RIC (')) { SetPara $p 'RIC (Recurrent Item Co-occurrence) là phương pháp gợi ý theo item có tính đến thứ tự sản phẩm trong phiên. Trọng số được cập nhật đệ quy theo hệ số α (0 < α < 1):' }
    elseif ($t -match 'score_new\s*=') { SetPara $p 'w_i(t) = α · w_i(t−1) + (1−α) · c_i(t)' }
    elseif ($t.StartsWith('Hệ số α càng lớn')) { SetPara $p 'Trong công thức, c_i(t) là tín hiệu đồng xuất hiện của sản phẩm i ở bước hiện tại. α càng lớn thì trọng số cũ được giữ lại nhiều hơn; α càng nhỏ thì tín hiệu hiện tại tác động mạnh hơn [1].' }
    elseif ($t.StartsWith('Mỗi phương pháp có điểm mạnh riêng')) { SetPara $p ($t + ' Tập dữ liệu YOOCHOOSE được giới thiệu trong RecSys Challenge 2015 và có thể dùng làm tham chiếu cho đánh giá ngoại tuyến [4]; phiên bản KhoaLuan hiện sử dụng dữ liệu lượt xem trong bộ dữ liệu dự án.') }
    elseif ($t.StartsWith('JWT (JSON Web Token)')) { SetPara $p ($t -replace ' \[15\]','') }
  }

  # Correct outdated payment descriptions in Chapters 3 and 5.
  $s3 = ChildIndex 'CHƯƠNG 3.'
  $s5 = ChildIndex 'CHƯƠNG 5.'
  $s6 = ChildIndex 'CHƯƠNG 6.'
  for ($i=$s3; $i -lt $s5; $i++) {
    $p = $body.ChildNodes[$i]
    if ($p.LocalName -eq 'p' -and (ParaText $p) -match 'Nhóm mua hàng:') {
      SetPara $p 'Nhóm mua hàng: giỏ hàng, đặt hàng, tạo yêu cầu thanh toán VNPay/MoMo, tiếp nhận callback/IPN, theo dõi đơn, mua lại và gửi yêu cầu hoàn tiền. Giao dịch thật cần cấu hình tài khoản cổng thanh toán.' $true
    }
  }
  for ($i=$s5; $i -lt $s6; $i++) {
    $p = $body.ChildNodes[$i]
    if ($p.LocalName -eq 'p' -and (ParaText $p) -match 'Thanh toán ở mức mô phỏng') {
      SetPara $p 'Backend đã có luồng tạo yêu cầu thanh toán VNPay/MoMo và xử lý callback/IPN; giao dịch trên cổng phụ thuộc cấu hình tài khoản và môi trường sandbox. Hoàn tiền chưa tự động gửi lệnh qua cổng thanh toán.' $true
    }
  }

  # Cite the FastAPI documentation at its implementation description.
  $s4 = ChildIndex 'CHƯƠNG 4.'
  for ($i=$s4; $i -lt $s5; $i++) {
    $p = $body.ChildNodes[$i]
    if ($p.LocalName -eq 'p' -and (ParaText $p).StartsWith('Dịch vụ FastAPI công bố') -and (ParaText $p) -notmatch '\[13\]') {
      SetPara $p ((ParaText $p) + ' [13].') $false
    }
  }

  # Add accurate payment status and development notes in Chapter 7 without changing its layout.
  $s7 = ChildIndex 'CHƯƠNG 7.'
  for ($i=$s7; $i -lt $body.ChildNodes.Count; $i++) {
    $p = $body.ChildNodes[$i]
    if ($p.LocalName -ne 'p') { continue }
    $t = ParaText $p
    if ($t -match '5 microservice') { SetPara $p 'Tổ chức hệ thống: giao diện React, API Node.js/Express, dịch vụ ML Python/FastAPI, PostgreSQL và Redis; Docker Compose quản lý năm dịch vụ triển khai.' $true }
    elseif ($t.StartsWith('Cơ sở dữ liệu mẫu')) { SetPara $p 'Dữ liệu seed minh họa gồm 24 người dùng, 101 sản phẩm, 51 đơn hàng và lượt xem sản phẩm phục vụ kiểm thử luồng nghiệp vụ và mô hình.' $true }
    elseif ($t -match 'Thanh toán mô phỏng') { SetPara $p 'Thanh toán: backend có luồng tạo yêu cầu VNPay/MoMo, callback/IPN và cập nhật trạng thái; việc giao dịch thật phụ thuộc cấu hình tài khoản cổng thanh toán. Hoàn tiền chưa tự động gửi lệnh qua cổng.' $true }
    elseif ($t -match 'Kết nối cổng thanh toán VNPAY') { SetPara $p 'Kiểm thử VNPay/MoMo trên sandbox và môi trường được cấp phép; hoàn thiện đối soát, xử lý giao dịch lặp và quy trình hoàn tiền.' $true }
    elseif ($t -match 'React Native') { SetPara $p ($t + ' [9].') $true }
    elseif ($t -match 'tập đoàn food|food/cửa hàng') { SetPara $p 'Thử nghiệm với các cửa hàng thuộc nhiều ngành hàng, sau đó xây dựng chính sách đối tác dựa trên phản hồi và dữ liệu vận hành.' $true }
    elseif ($t -match 'sàn thương mại điện tử đồ ăn') { SetPara $p 'Dự án đã xây dựng nền tảng thương mại điện tử đa người bán và tích hợp các chức năng hỗ trợ khách hàng, đối tác, quản trị viên cùng dịch vụ gợi ý sản phẩm.' }
    elseif ($t.StartsWith('Dự án thành công trong việc xây dựng một sàn')) { SetPara $p 'Đề tài đã xây dựng nền tảng thương mại điện tử đa người bán với các chức năng dành cho khách hàng, đối tác kinh doanh và quản trị viên, đồng thời tích hợp dịch vụ gợi ý dựa trên phân cụm khách hàng và hành vi theo phiên. Kết quả phù hợp cho mục tiêu học tập, trình diễn và kiểm thử; trước khi vận hành thương mại cần đánh giá trên dữ liệu thực, kiểm thử các tích hợp thanh toán và hoàn thiện các yêu cầu vận hành sản xuất.' }
    elseif ($t.StartsWith('Chúc dự án sắp tới')) { SetPara $p '' }
    elseif ($t -match 'Hướng phát triển.*giao diện|Thêm module giao diện') { SetPara $p ($t + ' Nếu mở rộng trợ lý hỏi đáp, có thể nghiên cứu RAG để truy xuất thông tin sản phẩm và chính sách trước khi sinh câu trả lời; đây là hướng tương lai [3].') $true }
  }

  # Replace the full bibliography with the user's numbered list.
  $refs = ReadMarkdown (Join-Path $SourceDir 'refs.md') $false
  $refStart = ChildIndex 'DANH MỤC TÀI LIỆU THAM KHẢO'
  $refNodes = [System.Collections.Generic.List[System.Xml.XmlElement]]::new()
  for ($i=$refStart; $i -lt $body.ChildNodes.Count; $i++) {
    $n = $body.ChildNodes[$i]
    if ($n.LocalName -eq 'p' -and (ParaText $n).Trim()) { $refNodes.Add($n) }
  }
  if ($refNodes.Count -ne $refs.paragraphs.Count) { throw "Bibliography paragraph count mismatch: docx=$($refNodes.Count), source=$($refs.paragraphs.Count)" }
  for ($i=0; $i -lt $refNodes.Count; $i++) { SetPara $refNodes[$i] $refs.paragraphs[$i].text $false }

  $entry.Delete()
  $newEntry = $zip.CreateEntry('word/document.xml', [System.IO.Compression.CompressionLevel]::Optimal)
  $writer = [System.IO.StreamWriter]::new($newEntry.Open(), [System.Text.UTF8Encoding]::new($false))
  $xml.Save($writer)
  $writer.Dispose()
} finally { $zip.Dispose() }

Get-Item -LiteralPath $OutputDocx | Select-Object FullName, Length, LastWriteTime
