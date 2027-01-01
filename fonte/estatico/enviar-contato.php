<?php
// Recebe o formulário de contato.html e envia por e-mail, com a foto em anexo.
const EMAIL = 'contato@jardineirorj.com.br'; // destino e remetente (o remetente precisa ser do domínio)
const SITE = 'https://jardineirorj.com.br/';
const MAX_FOTO = 10 * 1024 * 1024;
const TIPOS = [IMAGETYPE_JPEG => 'jpg', IMAGETYPE_PNG => 'png', IMAGETYPE_WEBP => 'webp'];
date_default_timezone_set('America/Sao_Paulo');

function fim(bool $ok, string $msg): never {
    $titulo = $ok ? 'Mensagem enviada!' : 'Não foi possível enviar';
    http_response_code($ok ? 200 : 400);
    header('X-Robots-Tag: noindex');
    echo '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' . $titulo . '</title>'
        . '<div style="font-family:Arial,sans-serif;max-width:520px;margin:80px auto;padding:0 20px;text-align:center"><h1 style="color:' . ($ok ? '#087046' : '#b3261e') . ';font-size:1.5rem;margin:0 0 10px">' . $titulo . '</h1>'
        . '<p style="color:#555;line-height:1.5">' . htmlspecialchars($msg) . '</p><p><a href="' . SITE . '" style="display:inline-block;margin-top:14px;padding:11px 26px;background:#173e4d;color:#fff;text-decoration:none;border-radius:8px">Voltar ao site</a></p></div></html>';
    exit;
}
function campo(string $nome, int $max): string {
    $v = $_POST[$nome] ?? '';
    return is_string($v) ? mb_substr(trim($v), 0, $max) : '';
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') fim(false, 'Use o formulário da página de contato.');
if (!$_POST) fim(false, 'A foto é grande demais. Envie uma menor, de até 10 MB.'); // o PHP descarta tudo acima do limite
if (campo('website', 10) !== '') fim(true, 'Obrigado pelo contato.'); // campo escondido: só robô preenche

$nome = campo('nome', 100);
$email = campo('email', 200);
$telefone = campo('telefone', 40);
$mensagem = campo('mensagem', 5000);
if ($nome === '' || $email === '' || $mensagem === '') fim(false, 'Preencha nome, e-mail e mensagem.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) fim(false, 'O e-mail informado não é válido.');

$foto = $_FILES['foto'] ?? null;
$anexo = '';
if ($foto && $foto['error'] !== UPLOAD_ERR_NO_FILE) {
    if ($foto['error'] !== UPLOAD_ERR_OK || $foto['size'] > MAX_FOTO) fim(false, 'A foto não chegou inteira ou passa de 10 MB. Envie uma menor.');
    $tipo = @getimagesize($foto['tmp_name'])[2] ?? 0;
    if (!isset(TIPOS[$tipo])) fim(false, 'Envie a foto em JPG, PNG ou WEBP.');
    $anexo = 'foto-do-jardim.' . TIPOS[$tipo];
}

$texto = "Novo contato pelo site\n\nNome: $nome\nE-mail: $email\nTelefone: " . ($telefone ?: 'não informado') . "\n\nMensagem:\n$mensagem\n\nFoto em anexo: " . ($anexo ? 'sim' : 'não') . "\nEnviado em: " . date('d/m/Y H:i') . "\n";
$limite = bin2hex(random_bytes(16));
$corpo = "--$limite\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($texto));
if ($anexo) $corpo .= "--$limite\r\nContent-Type: " . image_type_to_mime_type($tipo) . "; name=\"$anexo\"\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"$anexo\"\r\n\r\n" . chunk_split(base64_encode(file_get_contents($foto['tmp_name'])));
$corpo .= "--$limite--\r\n";
mb_internal_encoding('UTF-8');
$assunto = mb_encode_mimeheader('Contato pelo site - ' . preg_replace('/\s+/', ' ', $nome), 'UTF-8', 'B');
$cabecalho = ['From' => 'Site Jardineiro RJ <' . EMAIL . '>', 'Reply-To' => $email, 'MIME-Version' => '1.0', 'Content-Type' => "multipart/mixed; boundary=\"$limite\""];
if (mail(EMAIL, $assunto, $corpo, $cabecalho, '-f' . EMAIL)) fim(true, 'Recebemos sua mensagem. Retornaremos em breve.');
fim(false, 'O e-mail não saiu. Chame no WhatsApp (21) 97202-5533.');
