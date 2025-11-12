import os
import shutil

from src.copystatic import copy_files_recursive
from src.generate_page import generate_page

dir_path_static = "./static"
dir_path_public = "./public"
dir_path_content = "./content"
template_path = "./template.html"


def main():
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)

    print("Generating page...")
    for root, dirnames, files in os.walk(dir_path_content):
        if "index.md" in files:
            in_path = os.path.join(root, "index.md")
            rel = os.path.relpath(root, dir_path_content)
            out_dir = os.path.join(dir_path_public, rel)
            out_path = os.path.join(out_dir, "index.html")
            os.makedirs(out_dir, exist_ok=True)
            generate_page(in_path, template_path, out_path)


main()
