import os
import shutil
import sys
from gencontent import generate_page, generate_pages_recursive

def copy_files_recursive(source_dir, dest_dir):
		if not os.path.exists(dest_dir):
			os.mkdir(dest_dir)
		for item in os.listdir(source_dir):
			from_path = os.path.join(source_dir, item)
			to_path = os.path.join(dest_dir, item)
			if os.path.isfile(from_path):
				shutil.copy(from_path, to_path)
			else:
				copy_files_recursive(from_path, to_path)


def main():
	if len(sys.argv) > 1:
		basepath = sys.argv[1]
	else:
		basepath = "/"
	if os.path.exists("./docs"):
		shutil.rmtree("./docs")
	
	copy_files_recursive("./static", "./docs")
	generate_pages_recursive("content", "template.html", "docs", basepath)

main()
