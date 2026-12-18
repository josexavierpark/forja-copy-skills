#!/usr/bin/env bash
# Confere se a máquina tem o que as skills e a forja tripla precisam. Não instala nada e não gasta crédito.
# Uso: bash verificar.sh
S="$HOME/.claude/skills"
ok=0; falta=0
bom()  { echo "  [ok]    $1"; ok=$((ok+1)); }
ruim() { echo "  [FALTA] $1"; falta=$((falta+1)); }

echo "Skills instaladas"
PACOTE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for s in $(ls "$PACOTE/skills"); do
  [ -f "$S/$s/SKILL.md" ] && bom "$s" || ruim "$s (rode o instalar.sh)"
done

echo
echo "Swipes embutidos"
[ -f "$S/forja-ads/swipe/_index.md" ] && bom "anúncios: $(grep -c '^## [A-Z]*-[0-9]' "$S/forja-ads/swipe/_index.md") no índice" || ruim "swipe de anúncios"
[ -f "$S/forja-vsl/swipe/_selecao.md" ] && bom "VSLs: $(ls "$S/forja-vsl/swipe/saude" "$S/forja-vsl/swipe/diversos" 2>/dev/null | grep -c '^VSL')" || ruim "swipe de VSL"
[ -f "$S/forja-mini-vsl/swipe/INDEX.md" ] && bom "mini-VSLs: $(ls "$S/forja-mini-vsl/swipe/roteiros" | grep -c '^MV')" || ruim "swipe de mini-VSL"
[ -f "$S/forja-pagina-maxima/swipe/_index.md" ] && bom "páginas: tabela de doadoras" || ruim "swipe de páginas"
[ -f "$S/forja-ads/swipe-org/_index.md" ] && bom "orgânicos: $(grep -c '^## ORG-' "$S/forja-ads/swipe-org/_index.md")" || ruim "swipe de orgânicos"
[ -f "$S/forja-quiz-nhb/swipe/INDEX.md" ] && bom "funis de quiz: $(ls "$S/forja-quiz-nhb/swipe" | grep -vc INDEX)" || ruim "swipe de quiz"

echo
echo "Programas"
command -v python3 >/dev/null && bom "python3 ($(python3 --version 2>&1))" || ruim "python3 (no Mac: xcode-select --install)"
command -v claude >/dev/null && bom "claude (Claude Code no terminal: escritor Sonnet)" || ruim "claude no terminal (instale o Claude Code CLI)"
CODEX="${CODEX_BIN:-$(command -v codex 2>/dev/null || ls -d ~/.antigravity-ide/extensions/openai.chatgpt-*/bin/macos-aarch64/codex 2>/dev/null | sort -V | tail -1)}"
if [ -n "$CODEX" ] && [ -x "$CODEX" ]; then
  bom "codex ($CODEX: escritor GPT)"
  [ -f "$HOME/.codex/auth.json" ] && bom "codex com login feito" || ruim "login do codex (rode: codex login)"
else
  ruim "codex (escritor GPT; veja "Chaves e programas opcionais" no README)"
fi

echo
echo "Chave do DeepSeek (escritor Flash)"
if [ -n "${DEEPSEEK_API_KEY:-}" ]; then bom "DEEPSEEK_API_KEY na variável de ambiente"
elif grep -qs "DEEPSEEK_API_KEY=sk-" "$HOME/.config/deepseek/.env"; then bom "~/.config/deepseek/.env"
else ruim "chave do DeepSeek (crie ~/.config/deepseek/.env; veja o README)"; fi

echo
echo "Opcionais (transcrição: raio-x-ad, engenharia-de-roteiro)"
command -v ffmpeg >/dev/null && bom "ffmpeg" || echo "  [opcional] ffmpeg (brew install ffmpeg)"
command -v yt-dlp >/dev/null && bom "yt-dlp" || echo "  [opcional] yt-dlp (brew install yt-dlp)"
if [ -n "${GROQ_API_KEY:-}" ] || grep -qs "gsk_" "$HOME/.config/groq/apigroq.txt" "$HOME/.config/raio-x-ad/.env"; then bom "chave da Groq"
else echo "  [opcional] chave da Groq em ~/.config/groq/apigroq.txt"; fi
command -v agy >/dev/null && bom "agy (escritor Gemini da forja-dupla)" || echo "  [opcional] agy (só para a forja-dupla)"

echo
echo "Teste do buscador de anúncios (sem custo)"
if python3 "$S/forja-ads/scripts/buscar_swipe.py" buscar emagrecer --nicho saude --limite 2 >/tmp/forja-teste.$$ 2>&1; then
  bom "buscar_swipe.py respondeu"; sed -n 2,3p /tmp/forja-teste.$$ | cut -c1-110 | sed 's/^/          /'
else
  ruim "buscar_swipe.py deu erro:"; sed 's/^/          /' /tmp/forja-teste.$$
fi
rm -f /tmp/forja-teste.$$

echo
echo "$ok ok, $falta faltando."
[ "$falta" -eq 0 ] && echo "Tudo pronto. Abra o Claude Code e peça, por exemplo: \"forja-ads: modelar um anúncio para a minha oferta\"."
