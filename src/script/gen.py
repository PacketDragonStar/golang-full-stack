import os
import sys


def create_folders_and_files(directory_file):
    if not os.path.isfile(directory_file):
        print(f"ERROR: directory file not found: {directory_file}", file=sys.stderr)
        return False

    try:
        with open(directory_file, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except OSError as e:
        print(f"ERROR: failed to read {directory_file}: {e}", file=sys.stderr)
        return False

    current_chapter = None
    folder_name = None
    errors = 0

    for line_num, line in enumerate(lines, start=1):
        if line.strip():
            line = str(line).replace("*", "")
            line = str(line).replace("/", "-")
            if line.startswith('第'):
                current_chapter = line.strip()
                folder_name = current_chapter
                try:
                    os.makedirs(folder_name, exist_ok=True)
                except OSError as e:
                    print(f"ERROR: failed to create directory '{folder_name}' "
                          f"(line {line_num}): {e}", file=sys.stderr)
                    errors += 1
                    current_chapter = None
            else:
                if current_chapter and folder_name:
                    topic_name = line.strip()
                    file_name = topic_name + '.md'
                    file_path = os.path.join(folder_name, file_name)
                    try:
                        with open(file_path, 'w', encoding='utf-8') as topic_file:
                            topic_file.write(f'# {topic_name}\n\n')
                    except OSError as e:
                        print(f"ERROR: failed to write '{file_path}' "
                              f"(line {line_num}): {e}", file=sys.stderr)
                        errors += 1

    if errors:
        print(f"Completed with {errors} error(s).", file=sys.stderr)
        return False
    return True


if __name__ == "__main__":
    directory_file = "目录.md"
    if not create_folders_and_files(directory_file):
        sys.exit(1)