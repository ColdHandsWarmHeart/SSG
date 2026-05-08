from blocktype import markdown_to_html_node
import os

def extract_title(markdown):
    if "#" not in markdown:
        raise Exception("No h1 header.")
    first = markdown.lstrip("# ")
    second = first.rstrip()
    return second

def generate_page(from_path, template_path, dest_path, basepath):
	print(f"Generating path from {from_path} to {dest_path} using {template_path}", basepath)
	with open(from_path) as f:
		markdown_content = f.read()
	with open(template_path) as f:
		template_content = f.read()
	htmlnode = markdown_to_html_node(markdown_content)
	html_content = htmlnode.to_html()
	title = extract_title(markdown_content)
	new_title = template_content.replace("{{ Title }}", title)
	template_replacement = new_title.replace("{{ Content }}", html_content)
	basepath_replacement1 = template_replacement.replace('href="/', f'href="{basepath}')
	basepath_replacement2 = basepath_replacement1.replace('src="/', f'src="{basepath}')
	os.makedirs(os.path.dirname(dest_path), exist_ok=True)
	with open(dest_path, "w") as f:
		f.write(basepath_replacement2)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
	for entry in os.listdir(dir_path_content):
		source_path = os.path.join(dir_path_content, entry)
		if os.path.isfile(source_path):
			dest_file = os.path.join(dest_dir_path, entry.replace(".md", ".html"))
			generate_page(source_path, template_path, dest_file, basepath)
		else:
			dest_dir = os.path.join(dest_dir_path, entry)
			if not os.path.exists(dest_dir):
				os.makedirs(dest_dir)
			generate_pages_recursive(source_path, template_path, dest_dir, basepath)
			
