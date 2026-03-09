
#include <stdio.h>
#include <stdlib.h>
#include <dirent.h>
#include <string.h>

void list_deb_files(const char *path) {
    struct dirent *entry;
    DIR *dir = opendir(path);

    if (!dir) {
        perror("Cannot open directory");
        return;
    }

    while ((entry = readdir(dir)) != NULL) {
        if (strstr(entry->d_name, ".deb")) {
            printf("%s\n", entry->d_name);
        }
    }

    closedir(dir);
}

int main(int argc, char *argv[]) {

    if (argc < 2) {
        printf("Usage: gdgui-list <directory>\n");
        return 1;
    }

    list_deb_files(argv[1]);

    return 0;
}
