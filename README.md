# ComfyUI Prompt Clean Append

A small ComfyUI custom node that cleans up prompt text and appends style terms.

The node is named **Prompt Clean Append**. It accepts an existing prompt, removes exact matching unwanted comma-separated prompt tokens, appends new prompt text, and outputs a final string that can be connected to `CLIPTextEncode`.

## Installation

Open a terminal and go to your ComfyUI custom nodes folder:

```bash
cd ComfyUI/custom_nodes
```

Clone this repository:

```bash
git clone https://github.com/kryzbell2/comfyui-prompt-clean-append.git
```

Restart ComfyUI.

## Basic Workflow

Connect your nodes like this:

```text
prompt reader positive output -> Prompt Clean Append text input
Prompt Clean Append text output -> CLIPTextEncode text input
```

The node appears in the ComfyUI add-node menu under:

```text
text/prompt
```

## Inputs

- `text`: Original prompt text, usually from a prompt reader.
- `remove_terms`: Terms to remove. Use one term per line or comma-separated terms.
- `append_text`: Text to append after cleanup.
- `separator`: Separator used for the final prompt. Default is `, `.
- `case_sensitive`: Match terms with exact case when enabled. Default is off.

## Outputs

- `text`: The cleaned and appended final prompt.
- `removed_terms`: Terms that were actually removed.
- `removed_count`: Number of removed prompt tokens.

## Example

Input prompt:

```text
masterpiece, amazing quality, illustration, CG, Shadowheart, forest, close_up
```

Remove terms:

```text
illustration
CG
```

Append text:

```text
realistic facial proportions, photorealistic studio portrait, natural skin texture
```

Output:

```text
masterpiece, amazing quality, Shadowheart, forest, close_up, realistic facial proportions, photorealistic studio portrait, natural skin texture
```

## Cartoon-to-Realistic Remove List

```text
anime
cartoon
illustration
CG
cel shading
flat colors
line art
exaggerated eyes
simplified features
```

## Example Append Text

```text
realistic facial proportions, photorealistic studio portrait, natural skin texture, detailed eyes, realistic hair strands, subtle makeup, soft cinematic lighting, high detail, sharp focus
```

## Notes

This node treats the source prompt as comma-separated tokens. It removes only exact token matches, preserves the order of remaining tokens, removes empty tokens, removes duplicate surviving tokens, and then appends the requested text.
