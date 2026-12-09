# Lançamento do Curso Storymaker Oficial — passo a passo

09/12/2026 · para fechar antes do dia 15 (plano da Revory). Os nomes dos menus podem mudar um pouco de uma versão para outra dos painéis; o caminho é este.

Ordem sugerida: **1. e-mail → 2. Instagram → 3. Meta (portfólio, Pixel, parceiro, cartão) → 4. Kiwify (com o Pixel) → 5. me mandar os links.**

---

## 1. E-mail de contato: contato@storymakeroficial.com.br

O site já está configurado com este endereço (aparece no rodapé). Falta criar a caixa:

1. Entre no **hPanel da Hostinger** → **E-mails** → escolha o domínio `storymakeroficial.com.br`.
2. **Criar conta de e-mail**: `contato` · senha forte (guarde no gerenciador de senhas).
3. Se o plano não tiver e-mail incluso, o próprio hPanel oferece o plano de e-mail da Hostinger para o domínio.
4. Para ler no celular: no app **Gmail** → Adicionar conta → Outra → use os dados de IMAP/SMTP que o hPanel mostra.
5. Mande um e-mail de teste para `contato@storymakeroficial.com.br` e responda dele.

Use este e-mail também no **Instagram**, na **Kiwify** (e-mail de suporte do produto) e no **Meta**.

---

## 2. Instagram oficial (perfil novo da marca, não o da DocMe)

1. No app do Instagram: **Adicionar conta → Criar nova conta**, com o e-mail `contato@storymakeroficial.com.br`.
2. **Nome de usuário:** `@storymakeroficial`. Se estiver ocupado: `@storymaker.oficial` ou `@storymakeroficialbr`.
3. **Nome no perfil:** Storymaker Oficial · Cobertura mobile
4. **Conta profissional:** Configurações → Tipo de conta → **Conta profissional** → categoria **Educação** → **Empresa**.
5. **Foto:** o logo (marca laranja do Storymaker Oficial) — está em `site/assets/img/`.
6. **Bio** (sem promessa de ganho, regra do Meta):

   > Storymaker: stories, reels e cobertura de eventos com o celular.
   > Método prático, com bastidores reais.
   > Método desenvolvido pela DocMe Comunicação.

7. **Link na bio:** `https://storymakeroficial.com.br`
8. **Ligue o perfil ao portfólio empresarial do Meta** (passo 3.1): Configurações do Instagram → Central de Contas, ou pelo Business Settings → Contas do Instagram → Adicionar.
9. **Me mande o @**: eu coloco no site (campo `instagram` do `site/assets/js/config.js`; o link aparece sozinho no rodapé).

Sugestão: publique 3 posts antes do anúncio rodar (o anúncio leva as pessoas ao perfil). Use os carrosséis que já estão em `docs/carrosseis/` e o plano de conteúdo.

---

## 3. Meta: portfólio, Pixel, acesso de parceiro e cartão

**Antes:** peça à Revory o **ID do portfólio empresarial** deles (um número de 15 a 16 dígitos). É com ele que você compartilha os ativos. Não é preciso passar senha nenhuma.

### 3.1 Portfólio empresarial (Business Manager)
1. Acesse **business.facebook.com/settings**. Se ainda não tiver portfólio da marca, crie: **Storymaker Oficial**, com o e-mail de contato.
2. **Contas → Contas de anúncios → Adicionar → Criar conta de anúncios**: nome `Storymaker Oficial`, fuso **São Paulo**, moeda **BRL**.
3. **Contas → Contas do Instagram → Adicionar** o @ novo.

### 3.2 Pixel (conjunto de dados)
1. **Fontes de dados → Conjuntos de dados (Pixels) → Adicionar** → nome `Storymaker Oficial` → Web.
2. Copie o **ID do Pixel** (só números). Ele vai na Kiwify (passo 4.6) e a Revory usa nas páginas de venda.
3. **Segurança da marca → Domínios → Adicionar** `storymakeroficial.com.br` → verificação por **registro TXT**: copie o TXT e cole no hPanel da Hostinger → **DNS** → Adicionar registro TXT. Volte e clique em Verificar (pode levar algumas horas).

### 3.3 Acesso de parceiro (Revory)
1. **Usuários → Parceiros → Adicionar → "Dar a um parceiro acesso aos seus ativos"** → cole o **ID do portfólio da Revory**.
2. Marque e dê as permissões:
   - **Conta de anúncios** `Storymaker Oficial`: **Gerenciar campanhas** (e "Ver desempenho").
   - **Conjunto de dados / Pixel** `Storymaker Oficial`: **Gerenciar** (ou "Usar conjunto de dados").
   - **Página do Facebook** e **conta do Instagram** da marca: acesso de anúncios (para os anúncios saírem com o perfil da marca).
3. Avise a Revory para aceitar.

### 3.4 Cartão da conta (a verba é sua)
1. **Cobrança e pagamentos → Contas de anúncios → Storymaker Oficial → Adicionar forma de pagamento** → cartão (ou Pix/saldo pré-pago).
2. Defina um **limite de gastos da conta** de **R$ 1.138** (verba do teste com impostos, plano da Revory) para nada passar disso.
3. O cartão fica só na sua conta: a Revory opera, mas não vê os dados do cartão.

### 3.5 Instagram e Página para anúncios
- Se não houver Página do Facebook da marca, crie uma (**Storymaker Oficial**) e ligue ao Instagram. O Meta usa a Página para veicular.
- Regras dos anúncios (CLAUDE.md): sem promessa de ganho, **excluir a cidade de Piracicaba** da segmentação (região metropolitana pode), nada de crianças nos anúncios.

---

## 4. Checkout na Kiwify — Curso Storymaker Oficial

### 4.1 Produto principal
1. **Produtos → Criar produto → Área de membros (curso)**.
2. **Nome:** Curso Storymaker Oficial
3. **Preço:** R$ 49,90 (pagamento único). Formas: Pix, cartão (parcelamento permitido) e boleto.
4. **Descrição** (sem promessa de ganho):

   > Aprenda o método da DocMe Comunicação para cobrir eventos com o celular: briefing com o cliente, sequência de stories que conta uma história, captação e áudio, edição no celular com entrega no mesmo dia e a sua proposta.
   > 6 aulas práticas + aula bônus de valor-hora com planilha + checklist de pré-produção + checklist de áudio.
   > Use o celular que você já tem. 7 dias de garantia.

5. **Garantia:** 7 dias (igual ao que o vídeo e a página dizem).
6. **E-mail de suporte:** contato@storymakeroficial.com.br
7. **Imagem do produto:** capa 1:1 — posso gerar a partir da capa das aulas, se quiser.

### 4.2 Área de membros (aulas)
Módulo único, nesta ordem (vídeos gravados + arquivos da pasta `STORYMAKER OFICIAL — APRESENTAÇÕES DO CURSO`):

| Aula | Anexos da aula |
|---|---|
| Aula 01 — O que é storymaker | — |
| Aula 02 — Briefing | Seu evento é amanhã (gratuito) |
| Aula 03 — Olhar e sequência | — |
| Aula 04 — Kit, áudio e imprevistos | Checklist de áudio (bônus) |
| Aula 05 — Edição e entrega | — |
| Aula 06 — Proposta e preço | — |
| Bônus 01 — Valor-hora | Planilha Meu valor-hora de storymaker.xlsx |
| (primeira aula ou "Materiais") | Checklist de pré-produção (bônus) |

Os arquivos estão em `Materiais complementares/Incluídos no curso/` e na pasta do Bônus.

### 4.3 Order bump: Roteiro de fim de ano (R$ 19)
1. O produto **Roteiro de fim de ano** precisa existir na Kiwify (produto digital, R$ 19, PDF `produtos/pdf/roteiro-de-fim-de-ano.pdf`).
2. No produto **Curso Storymaker Oficial → Checkout → Order bump → Adicionar** → escolha *Roteiro de fim de ano*.
3. **Título:** Leve também o Roteiro de fim de ano
4. **Texto:** Confraternização, Natal e Réveillon: o que gravar, em que ordem e como entregar no mesmo dia. Por + R$ 19.
5. Em janeiro, troque pelo **Modelo de briefing** (R$ 19), como no plano.

### 4.4 Upsell de 1 clique: Kit Lançamento (R$ 127)
1. O produto **Kit Lançamento** precisa existir na Kiwify (R$ 127).
2. No curso → **Upsell → Adicionar upsell** → escolha *Kit Lançamento* → a Kiwify gera o **código/botão de 1 clique** para colar na página de upsell (a Revory monta essa página; me mande o código se quiser que eu faça).
3. **Título:** Antes de começar: o Kit Lançamento
4. **Texto:** Checklist de cobertura + Modelo de contrato + Planilha de custos e horas + e-book Do briefing à história. Avulsos somam R$ 196; no kit, R$ 127.

> **Atenção, composição do kit:** no plano da Revory o Kit traz o **Checklist de pré-produção**, mas ele já vem **de bônus no curso**. Quem compra o curso e o kit receberia o mesmo checklist duas vezes. Sugestão: trocar por **Checklist de cobertura** (R$ 9) no kit do upsell. A soma dos avulsos continua R$ 196 (os dois checklists custam R$ 9). Decida antes de criar o produto.

### 4.5 Página de obrigado
- Mensagem: "Seu acesso chegou no e-mail. As aulas estão na área de membros da Kiwify." + link para o Instagram da marca.

### 4.6 Pixel e API de conversões na Kiwify
1. No curso → **Configurações → Pixel / Rastreamento → Facebook** → cole o **ID do Pixel** (passo 3.2).
2. Se a Kiwify pedir, gere no Gerenciador de Eventos um **token da API de conversões** e cole no mesmo lugar (não mande o token no chat nem por e-mail aberto).
3. Ative os eventos **Iniciar checkout** e **Compra**. Faça uma compra de teste (ou use o modo de teste) e confira no **Gerenciador de Eventos** se apareceram.
4. O bump e o upsell também disparam Compra: confira os valores (49,90 · 19 · 127).

### 4.7 Me mande
- O **link do checkout** do Curso Storymaker Oficial;
- o **link/código do upsell**;
- o **@ do Instagram**.

Eu coloco nos lugares certos (config do site, página `/aprenda/`, LEIA-MEs) e confiro se os botões abrem o checkout.

---

## O que eu não consigo fazer daqui

- Criar a caixa de e-mail, o Instagram, a conta de anúncios, o Pixel ou o produto na Kiwify: são contas suas, com login, cartão e verificação de identidade.
- Cadastrar o cartão: nunca passe dados de cartão, senha ou token pelo chat.

Método desenvolvido pela DocMe Comunicação.
