import os


def copy_directory(src, dst):

    if not os.path.exists(dst):
        os.mkdir(dst)

    for item in os.listdir(src):

        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

        if os.path.isfile(src_path):

            print(f"copy file: {src_path} -> {dst_path}")

            with open(src_path, "rb") as fsrc:
                data = fsrc.read()

            with open(dst_path, "wb") as fdst:
                fdst.write(data)

        else:

            print(f"enter directory: {src_path}")

            copy_directory(src_path, dst_path)
        print("ITEM:", item)

def delete_directory(path):

    if not os.path.exists(path):
        return

    for item in os.listdir(path):

        item_path = os.path.join(path, item)

        if os.path.isfile(item_path):
            print(f"delete file: {item_path}")
            os.remove(item_path)

        else:
            delete_directory(item_path)
            print(f"remove dir: {item_path}")
            os.rmdir(item_path)


def main():

    src = "static"
    dst = "public"

    # limpiar destino
    delete_directory(dst)

    if os.path.exists(dst):
        os.rmdir(dst)

    # copiar contenido
    copy_directory(src, dst)
    print("SRC:", src)
    print("DST:", dst)

if __name__ == "__main__":
    main()