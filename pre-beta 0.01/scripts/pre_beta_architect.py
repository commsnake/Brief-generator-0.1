import os
import sys

def create_blueprint():
    print("========================================")
    print("   PRE-BETA 0.01: SCENE ARCHITECT       ")
    print("========================================")
    
    # Collect Inputs
    genre = input("1. Target Genre (Contemporary/Sci-Fi/Fantasy): ") or "Contemporary"
    cast = input("2. Cast involved (comma separated): ") or "Unknown"
    location = input("3. Physical Location: ") or "Void"
    grit = input("4. 3 Sensory Textures (e.g. cold, salt, grease): ") or "none"
    blocking = input("5. Key Physical Action/Movement: ") or "none"
    objective = input("6. Narrative Objective of this scene: ") or "none"
    
    # --- SUPPLEMENTAL DATA (Looking in 'input' folder) ---
    input_dir = os.path.join(base_dir, "input")
    supplemental_data = ""
    
    if os.path.exists(input_dir):
        files = [f for f in os.listdir(input_dir) if f.endswith(('.md', '.txt'))]
        if files:
            supplemental_data += "\n### SUPPLEMENTAL RESEARCH / REFERENCE DATA ###\n"
            for filename in files:
                filepath = os.path.join(input_dir, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    supplemental_data += f"\n--- Reference: {filename} ---\n"
                    supplemental_data += f.read() + "\n"
    
    # Format the Prompt
    blueprint = f"""# SCENE DRAFT: {location}
### GENRE: {genre}
### CAST: {cast}
### SENSORY DNA: {grit}
### BLOCKING: {blocking}

### PRIMARY OBJECTIVE:
{objective}
{supplemental_data}
### INSTRUCTIONS:
- Apply the **Grit Prose Protocol V2**.
- Use **Noun-First** descriptions.
- Focus on the physical friction between the characters and the {location}.
- Maintain the **Anti-Pretzel Protocol** for all movements.
- Avoid all "AI Tells" (summary endings, rhythmic sentences).

[START SCENE]
"""
    
    # Save to file
    output_dir = os.path.join(base_dir, "output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = os.path.join(output_dir, "generated_scene_draft.md")
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(blueprint)
    
    print("\n" + "="*40)
    print(f"SUCCESS: Scene draft generated at: {filename}")
    if supplemental_data:
        print(f"INFO: Included {len(files)} supplemental research files from /input.")
    print("NEXT STEP: Run improved_codex_injector.py using this file as input.")
    print("="*40)

if __name__ == "__main__":
    try:
        create_blueprint()
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
        sys.exit(0)
