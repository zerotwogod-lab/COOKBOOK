def merge_files(file_list, result_file):
    data = []

    for file_name in file_list:
        with open(file_name, encoding='utf-8') as f:
            lines = f.readlines()
            data.append((file_name, len(lines), lines))

    data.sort(key=lambda x: x[1])

    with open(result_file, 'w', encoding='utf-8') as result:
        for file_name, count, lines in data:
            result.write(f"{file_name}\n")
            result.write(f"{count}\n")
            for line in lines:
                result.write(line)
            result.write("\n")
