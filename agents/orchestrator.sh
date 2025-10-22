#!/usr/bin/env bash
set -euo pipefail

clear

gum style --border double --margin "1 2" --padding "1 2" --border-foreground 212 \
  "🧠 Agentic AI Demo" "Compare direct LLM vs. Agentic reasoning (offline with Ollama)"

MODE=$(gum choose --header "Select mode:" "🧩 Agentic AI Mode" "💬 LLM-Only Mode" "❌ Exit")

case "$MODE" in
"❌ Exit")
  gum style --foreground 212 "👋 Exiting. Have a great day!"
  exit 0
  ;;
esac

GOAL=$(gum input --placeholder "Enter your goal (e.g. Ask about a personal subject not known to an LLM)")
gum style --foreground 212 "🎯 Goal: $GOAL"
GOAL="${GOAL}. If you don't know the exact answer, say I don't know"
gum style --width 80 $GOAL
sleep 1

# --- LLM-Only Mode ---
if [[ "$MODE" == "💬 LLM-Only Mode" ]]; then
  gum spin --spinner line --title "Querying LLM directly..." -- \
    ollama run mistral "$GOAL" >logs/llm_output.txt

  LLM_OUTPUT=$(cat logs/llm_output.txt)
  gum style --border double --width 80 --border-foreground 212 "💬 LLM Direct Response:" "$LLM_OUTPUT"

  gum confirm "Would you like to try the same question with Agentic AI?" && exec "$0"
  gum style --foreground 212 "✅ Done. LLM demo complete."
  exit 0
fi

# --- Agentic Mode ---
gum style --foreground 212 "🤖 Launching multi-agent pipeline..."
sleep 1

# --- Simplified tmux setup: must be run inside tmux ---
if [ -z "${TMUX:-}" ]; then
  gum style --foreground 196 "❌ This demo must be run inside an existing tmux session."
  gum style --foreground 244 "💡 Tip: Start one with 'tmux new -s demo' before running this script."
  exit 1
fi

# Save current pane ID to restore focus later
CURRENT_PANE=$(tmux display-message -p '#{pane_id}')

gum style --foreground 212 "📺 Setting up tmux layout for live agent logs..."

# Start by splitting vertically: left (current) + right (log pane container)
LOG_PANE=$(tmux split-window -h -P -F "#{pane_id}" "tail -f /dev/null")

# Function to create log tails horizontally under the right side
split_log_pane() {
  local base_pane="$1"
  local cmd="$2"
  local new_pane
  new_pane=$(tmux split-window -v -t "$base_pane" -P -F "#{pane_id}" "$cmd")
  echo "$new_pane"
}

# First log pane runs planner
[[ -e logs/planner.log ]] && rm logs/planner.log
PLANNER_PANE=$(tmux send-keys -t "$LOG_PANE" "tail -f logs/planner.log")

# Split vertically under that for researcher
[[ -e logs/researcher.log ]] && rm logs/researcher.log
RESEARCH_PANE=$(split_log_pane "$LOG_PANE" "tail -f logs/researcher.log")

# Split again for writer
[[ -e logs/writer.log ]] && rm logs/writer.log
WRITER_PANE=$(split_log_pane "$RESEARCH_PANE" "tail -f logs/writer.log")

# Arrange nicely
# tmux select-layout tiled >/dev/null 2>&1 || true

# Return focus to where orchestrator is running
tmux select-pane -t "$CURRENT_PANE"

# Run agents sequentially (in the parent shell)
gum spin --spinner line --title "Planning..." -- python3 agents/planner.py "$GOAL" >logs/planner_output.txt
PLAN=$(cat logs/planner_output.txt)
gum style --border rounded --width 80 --border-foreground 212 "📋 Plan Generated:" "$PLAN"

gum spin --spinner globe --title "Researching..." -- python3 agents/researcher.py "$PLAN" >logs/research_output.txt
RESEARCH=$(cat logs/research_output.txt)
gum style --border rounded --width 80 --border-foreground 221 "🔍 Research Complete:" "$RESEARCH"

gum spin --spinner monkey --title "Writing Report..." -- python3 agents/writer.py "$RESEARCH" >logs/final_report.txt
REPORT=$(cat logs/final_report.txt)
gum style --border double --width 80 --border-foreground 212 "🪶 Final Report:" "$REPORT"

# Attach to tmux logs view safely
if [ -n "${TMUX:-}" ]; then
  gum confirm "Switch to Agentic log window?" && tmux select-window -t "$TMUX_SESSION:logs"
else
  gum confirm "Attach to live agent logs in tmux?" && tmux attach -t "$TMUX_SESSION"
fi

gum style --foreground 212 "✅ Done! Agentic workflow completed."
