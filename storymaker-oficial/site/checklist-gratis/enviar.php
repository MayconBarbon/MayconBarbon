<?php
/*
 * Recebe o formulário da isca gratuita "Seu evento é amanhã".
 * - Grava nome, e-mail/WhatsApp, origem (ex.: blog-<artigo>) e a autorização na tabela "leads" do banco privado.
 * - Não grava IP (o limite de envios usa só um hash, como no cadastro), não envia nada a terceiros.
 * - Depois de gravar, leva para obrigado.html (download do PDF + oferta do curso).
 */
declare(strict_types=1);
require __DIR__ . '/../cadastro/_privado.php';
cabecalhos_privados();

$querJson = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');
function responder(bool $ok, string $msg, array $erros = []): void {
    global $querJson;
    if (!$ok && http_response_code() === 200) { http_response_code($erros ? 422 : 400); }
    if ($querJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'mensagem' => $msg, 'erros' => $erros], JSON_UNESCAPED_UNICODE);
    } elseif ($ok) {
        header('Location: obrigado.html', true, 303);
    } else {
        header('Content-Type: text/html; charset=utf-8');
        echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Checklist grátis</title>'
           . '<body style="font-family:system-ui;max-width:640px;margin:40px auto;padding:0 16px;color:#2b2a30"><h1>Não foi possível enviar</h1><p>' . e($msg) . '</p>'
           . ($erros ? '<ul><li>' . implode('</li><li>', array_map('e', $erros)) . '</li></ul>' : '')
           . '<p><a href="javascript:history.back()">Voltar e corrigir</a></p></body>';
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(405); header('Allow: POST'); exit; }

try {
    // Anti-robô: campo invisível vazio e envio com pelo menos 2 s de página aberta.
    if (trim($_POST['site'] ?? '') !== '') { responder(true, 'ok'); }
    $t = (int)($_POST['t'] ?? 0);
    if ($t > 0 && (time() * 1000 - $t) < 2000) { responder(false, 'Envio muito rápido. Confira os dados e tente de novo.'); }
    if (excedeu('lead', 10, 3600)) { http_response_code(429); responder(false, 'Muitos envios em pouco tempo. Tente de novo mais tarde.'); }

    $nome = mb_substr(trim(preg_replace('/\s+/u', ' ', (string)($_POST['nome'] ?? ''))), 0, 80);
    $email = mb_substr(trim((string)($_POST['email'] ?? '')), 0, 160);
    $wa = preg_replace('/\D+/', '', (string)($_POST['whatsapp'] ?? ''));
    $origem = mb_substr(preg_replace('/[^a-z0-9-]/i', '', (string)($_POST['origem'] ?? '')), 0, 80);

    $erros = [];
    if ($email === '' && $wa === '') { $erros[] = 'Informe seu e-mail ou WhatsApp.'; }
    if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) { $erros[] = 'O e-mail não parece válido.'; }
    if ($wa !== '' && !preg_match('/^\d{10,13}$/', $wa)) { $erros[] = 'O WhatsApp precisa ter DDD e número.'; }
    if (($_POST['consent'] ?? '') !== 'sim') { $erros[] = 'Marque a autorização de contato para receber o checklist.'; }

    registrar_tentativa('lead');
    if ($erros) { responder(false, 'Confira os campos abaixo.', $erros); }

    $p = db();
    $auto = $p->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql' ? 'INT AUTO_INCREMENT PRIMARY KEY' : 'INTEGER PRIMARY KEY AUTOINCREMENT';
    $p->exec("CREATE TABLE IF NOT EXISTS leads (
        id $auto,
        criado_em VARCHAR(25) NOT NULL,
        material VARCHAR(40) NOT NULL,
        nome VARCHAR(80) NOT NULL DEFAULT '',
        email VARCHAR(160) NOT NULL DEFAULT '',
        whatsapp VARCHAR(20) NOT NULL DEFAULT '',
        origem VARCHAR(80) NOT NULL DEFAULT '',
        consent_contato SMALLINT NOT NULL
    )");
    $p->prepare('INSERT INTO leads (criado_em, material, nome, email, whatsapp, origem, consent_contato) VALUES (?,?,?,?,?,?,?)')
      ->execute([agora(), 'evento-amanha', $nome, $email, $wa, $origem, 1]);
    responder(true, 'ok');
} catch (Throwable $ex) {
    error_log('isca: falha ao gravar (' . get_class($ex) . ')'); // sem dados pessoais
    http_response_code(500);
    responder(false, 'Não conseguimos registrar agora. Tente novamente em alguns minutos.');
}
