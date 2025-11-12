import os
import sys
from pathlib import Path
import shutil

from src.copystatic import copy_files_recursive
from src.generate_page import generate_page

dir_path_static = "./static"
dir_path_public = "./docs"
dir_path_content = "./content"
template_path = "./template.html"


def main():
    print("Deleting public directory...")
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)
    def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
        for filename in os.listdir(dir_path_content):
            from_path = os.path.join(dir_path_content, filename)
            dest_path = os.path.join(dest_dir_path, filename)
            if os.path.isfile(from_path):
                dest_path = Path(dest_path).with_suffix(".html")
                generate_page(from_path, template_path, dest_path, basepath)
            else:
                generate_pages_recursive(from_path, template_path, dest_path, basepath)
    print("Generating page...")
    generate_pages_recursive(dir_path_content, template_path, dir_path_public, basepath)

    
main()
