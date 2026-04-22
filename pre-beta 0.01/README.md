# Pre-Beta 0.01: Scene Architect

This folder contains the tools needed to generate the **Input Information** for the Beta 0.01 writing pipeline.

## Purpose
The **Beta 0.01** system (specifically the `improved_codex_injector.py`) requires a structured draft prompt to work effectively. This tool helps you create that prompt by ensuring all sensory and physical "Grit" requirements are met before the AI starts writing.

## Contents
- `scripts/pre_beta_architect.py`: A CLI tool to help you build a scene blueprint.
- `templates/SCENE_ARCHITECT_TEMPLATE.md`: A manual template if you prefer writing the blueprint yourself.
- `input/`: (NEW) Place extra research files here (e.g., `car_specs.txt`, `location_photos_desc.md`). The architect script will automatically inject these into your draft.
- `output/`: (NEW) Generated scene drafts are saved here.

## How to Use
1. Run the architect script:
   ```bash
   python scripts/pre_beta_architect.py
   ```
2. Answer the prompts regarding Genre, Cast, Sensory Details, and Objective.
3. The script will generate a file at `output/generated_scene_draft.md`.
4. Use that generated file as the `prompt_file` input for the **Beta 0.01** injector.
