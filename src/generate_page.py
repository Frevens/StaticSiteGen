import os

from markdown_to_html import markdown_to_html_node


def extract_title(markdown):

    lines = markdown.split("\n")

    for line in lines:
        stripped = line.strip()

        if stripped.startswith("# "):
            return stripped[2:].strip()

    raise Exception("No h1 header found")


def generate_page(from_path, template_path, dest_path, basepath):

    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        markdown = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_node = markdown_to_html_node(markdown)
    html_content = html_node.to_html()

    title = extract_title(markdown)

    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)

    if dest_dir != "" and not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    with open(dest_path, "w") as f:
        f.write(page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):

    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    for item in os.listdir(dir_path_content):

        src_path = os.path.join(dir_path_content, item)
        dest_path = os.path.join(dest_dir_path, item)

        if os.path.isfile(src_path):

            if src_path.endswith(".md"):

                dest_file = dest_path.replace(".md", ".html")

                generate_page(
                    src_path,
                    template_path,
                    dest_file,
                    basepath   # 👈 clave
                )

        else:
            generate_pages_recursive(
                src_path,
                template_path,
                dest_path,
                basepath
            )