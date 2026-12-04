#!/usr/bin/env bash
# Cria o .venv da raiz com o torch certo para o hardware (D-132).
#
#   ./setup.sh            # detecta e roda o uv sync
#   ./setup.sh --dry-run  # só mostra o comando
#
# - GPU NVIDIA com driver que aceita CUDA >= 13.2: uv sync --extra cu132 (o build das simulações)
# - GPU NVIDIA com driver mais antigo: uv sync --extra cpu, com aviso para atualizar o driver
# - macOS: uv sync (torch do PyPI, com MPS no Apple Silicon)
# - Sem GPU NVIDIA: uv sync --extra cpu (download menor)
#
# Outros argumentos vão direto para o uv sync.
set -euo pipefail
cd "$(dirname "$0")"

CUDA_MIN="13.2"
DRY=0
ARGS=()
for a in "$@"; do
    if [[ "$a" == "--dry-run" ]]; then DRY=1; else ARGS+=("$a"); fi
done

if ! command -v uv >/dev/null 2>&1; then
    echo "Erro: o uv não está instalado. Veja https://docs.astral.sh/uv/getting-started/installation/" >&2
    exit 1
fi

# Verdadeiro se a versão $1 >= $2 (formato maior.menor).
versao_ge() { [[ "$(printf '%s\n%s\n' "$2" "$1" | sort -V | head -n1)" == "$2" ]]; }

EXTRA=()
if [[ "$(uname -s)" == "Darwin" ]]; then
    echo "macOS: torch do PyPI (MPS no Apple Silicon, CPU no Intel)."
elif command -v nvidia-smi >/dev/null 2>&1 && nvidia-smi >/dev/null 2>&1; then
    GPU=$(nvidia-smi --query-gpu=name --format=csv,noheader | head -n1)
    CUDA=$(nvidia-smi | sed -n 's/.*CUDA Version: *\([0-9.]*\).*/\1/p' | head -n1)
    if [[ -n "$CUDA" ]] && versao_ge "$CUDA" "$CUDA_MIN"; then
        echo "GPU NVIDIA ($GPU), driver aceita CUDA $CUDA: build cu132."
        EXTRA=(--extra cu132)
    else
        echo "AVISO: GPU NVIDIA ($GPU), mas o driver só aceita CUDA ${CUDA:-?} (< $CUDA_MIN)." >&2
        echo "AVISO: instalando o build só CPU. Atualize o driver da NVIDIA e rode de novo para usar a GPU." >&2
        EXTRA=(--extra cpu)
    fi
else
    echo "Sem GPU NVIDIA: build só CPU."
    EXTRA=(--extra cpu)
fi

CMD=(uv sync "${EXTRA[@]}" "${ARGS[@]}")
echo "+ ${CMD[*]}"
if [[ $DRY -eq 0 ]]; then
    "${CMD[@]}"
fi
