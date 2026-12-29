python3 "/Users/jeonjelyong/WorkSpace/Z-Work/z-lab/ux-ui-lab/director-model-1.6.0/subject/after/scripts/latest-model.py" codex "${UX_UI_CODEX_REVIEW_MODEL:-terra}" --effort "${UX_UI_CODEX_REVIEW_EFFORT:-medium}"

CXC_MODE=off codex exec --ephemeral -s read-only \
  -m gpt-6.1-terra -c 'model_reasoning_effort="medium"' \
  -C "/private/var/folders/fd/j548rpgd0bz5n99xbntzf0100000gn/T/director-X02-suxlazle" - < "/Users/jeonjelyong/WorkSpace/Z-Work/z-lab/ux-ui-lab/director-model-1.6.0/runs/X02/prompt.md"
