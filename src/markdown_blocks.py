def markdown_to_blocks(markdown):
    result = []
    splits = markdown.split("\n\n")
    for split in splits:
        stripped = split.strip()
        if stripped != "":
            result.append(stripped)
    return result