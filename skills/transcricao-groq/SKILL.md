---
name: transcricao-groq
description: "Transcreve vídeos (Reels do Instagram, vídeos do YouTube ou
  arquivos enviados) em texto com marcas de tempo: baixa o vídeo, extrai o áudio
  em mono 16 kHz e transcreve com Groq whisper-large-v3-turbo. Use ao pedir
  transcrição ou análise da fala de um vídeo, ou quando a skill
  engenharia-de-roteiro ou legenda-de-video precisar da fala. Triggers PT:
  transcrever com groq, transcrição do reel, transcrever vídeo. Triggers EN:
  transcribe with groq."
---

# Transcrição de vídeos com Groq

Use quando o usuário pedir a transcrição ou a análise da fala de um vídeo: Reel do Instagram, vídeo do YouTube ou arquivo enviado. Transcrição é sempre pelo Groq.

## Procedimento

1. **Prepare uma pasta nova e vazia** no scratchpad da sessão (ou outra pasta temporária), separada de qualquer pasta de scripts: `W=<pasta>; mkdir -p "$W/m"`.

2. **Baixe o vídeo** (pule se o usuário enviou o arquivo):
   `yt-dlp -q -o "$W/m/video.%(ext)s" '<url>'`
   - `yt-dlp` e `ffmpeg` já estão instalados no Mac (`/opt/homebrew/bin`). Se faltarem: `uv venv -q "$W/v" && uv pip install -q --python "$W/v/bin/python" yt-dlp imageio-ffmpeg`.
   - Nunca passe cookies do navegador para contornar bloqueios: isso burla uma proteção do site e expõe a conta do usuário.
   - YouTube: tente uma vez. Se recusar (verificação de robô, login), não insista; siga "Caminho YouTube".

3. **Extraia o áudio:**
   `ffmpeg -y -loglevel error -i "$W"/m/video.* -vn -ac 1 -ar 16000 -b:a 48k "$W/m/audio.mp3"`
   - Mono e 16 kHz é o formato do Whisper: outros formatos aumentam o arquivo sem melhorar a transcrição.

4. **Transcreva com Groq.** Chave: `GROQ_API_KEY` no ambiente ou o arquivo `~/.config/groq/apigroq.txt`. Nunca a imprima nem a grave em outro arquivo.
   ```bash
   K=~/.config/groq/apigroq.txt
   curl -sS https://api.groq.com/openai/v1/audio/transcriptions \
     -H @<(printf 'Authorization: %s %s' Bearer "${GROQ_API_KEY:-$(cat "$K")}") \
     -F "file=@$W/m/audio.mp3" \
     --form-string model=whisper-large-v3-turbo \
     --form-string language=pt \
     --form-string response_format=verbose_json \
     --form-string 'timestamp_granularities[]=segment' > "$W/m/groq.json"
   ```
   - Informe o idioma da fala (`pt`, `es`, `en`): a detecção automática erra em falas curtas ou com música.
   - Use `--form-string` para os valores e `-F` só para o arquivo.
   - Se a API recusar pelo tamanho, reduza o bitrate do áudio ou corte em partes.

5. **Monte a transcrição** em Markdown: título, origem (URL ou arquivo), idioma, modelo e a indicação "sem revisão". Depois, um segmento por linha no formato `[m:ss] texto`, com o tempo do campo `start`. Grave onde o usuário pedir; sem pedido, em `transcricoes/<slug>.md` no diretório atual.

6. **Limpe:** apague o vídeo e o áudio baixados ao final.

## Caminho YouTube
- O padrão é Groq. Não troque por legenda sem o usuário autorizar.
- Se o download falhar, diga isso e ofereça: (a) ele envia o áudio ou vídeo em arquivo, e você segue do passo 3; (b) ele autoriza usar a legenda do YouTube (por exemplo, `yt-dlp --skip-download --write-auto-subs --sub-langs pt`).
- Com legenda: escreva no cabeçalho "legenda do YouTube, não é transcrição do Groq". Se for a automática, acrescente "pode ter erros": ela erra nomes próprios e números. A autorização vale só para aquele vídeo.
- Se não houver legenda, diga isso. Não force o download.

## Conferência antes de entregar
- Compare o tempo do último segmento com a duração do áudio (`ffprobe -v error -show_entries format=duration -of csv=p=0 "$W/m/audio.mp3"`). Diferença grande indica transcrição cortada.
- Leia os 3 primeiros e os 3 últimos segmentos. Vazios ou repetidos: refaça; o Whisper tende a repetir trechos em silêncio ou música.
- Ao resumir ou analisar, cada número, nome e citação precisa aparecer na transcrição.
- Diga que a transcrição não é exata quando houver música ou falas sobrepostas.

## Forma de entrega
- Transcrição completa primeiro e a análise pedida depois, em seções separadas.
- Cite o tempo de cada trecho usado na análise.
- Liste o que não foi possível verificar.
- Informe o custo do Groq quando o volume for relevante.
