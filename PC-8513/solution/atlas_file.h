#ifndef GRAPH_ATLAS_FILE_H
#define GRAPH_ATLAS_FILE_H
#include <fcntl.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

static const void *map_atlas_file(const char *dir,const char *file,size_t expected) {
    char path[4096];
    if (snprintf(path,sizeof(path),"%s/%s",dir,file)>=(int)sizeof(path)) return NULL;
    int fd=open(path,O_RDONLY);
    if (fd<0) return NULL;
    struct stat statbuf;
    if (fstat(fd,&statbuf) || statbuf.st_size<=0 ||
        (expected && expected!=(size_t)statbuf.st_size)) { close(fd);return NULL; }
    void *p=mmap(NULL,statbuf.st_size,PROT_READ,MAP_SHARED,fd,0);
    close(fd);
    return p==MAP_FAILED ? NULL : p;
}
#endif
