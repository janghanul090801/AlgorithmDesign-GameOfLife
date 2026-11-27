#include <stdio.h>
#include <stdlib.h>
#include "cJSON.h"

char *readLine();

int main(void) {
  char *input;

  while ((input = readLine()) != NULL) {
    cJSON *job = cJSON_Parse(input);
    free(input);

    double id = cJSON_GetObjectItem(job, "id")->valuedouble;
    double generation = cJSON_GetObjectItem(job, "generation")->valuedouble;
    int x = cJSON_GetObjectItem(job, "x")->valueint;
    int y = cJSON_GetObjectItem(job, "y")->valueint;
    int current = cJSON_IsTrue(cJSON_GetObjectItem(job, "current"));

    cJSON *board = cJSON_GetObjectItem(job, "board");
    cJSON *cells = cJSON_GetObjectItem(board, "cells");

    int width = cJSON_GetObjectItem(board, "width")->valueint;
    int height = cJSON_GetObjectItem(board, "height")->valueint;

    int count = 0;

    // 주변 셀 탐색
    for (int dy = -1; dy <= 1; dy++) {
      for (int dx = -1; dx <= 1; dx++) {
        if (dx == 0 && dy == 0)
          continue;

        int nx = x + dx;
        int ny = y + dy;

        if (nx < 0 || nx >= width || ny < 0 || ny >= height)
          continue;

        cJSON *row = cJSON_GetArrayItem(cells, ny);
        cJSON *cell = cJSON_GetArrayItem(row, nx);

        count += cJSON_IsTrue(cell);
      }
    }

    // 생존 여부
    int alive = count == 3 || (current && count == 2);

    printf("{\"type\":\"cell_result\",\"job_id\":%.0f,\"generation\":%.0f,\"x\":%d,\"y\":%d,\"alive\":%s}\n",
           id, generation, x, y, alive ? "true" : "false");
    fflush(stdout);
    
    cJSON_Delete(job);
  }

  return 0;
}

char *readLine(void) {
  size_t capacity = 256;
  size_t length = 0;

  char *input = malloc(capacity);

  int jsonChar;
  while ((jsonChar = getchar()) != EOF && jsonChar != '\n') {
    if (capacity <= length +1) {
      capacity *= 2;

      input = realloc(input, capacity);
    }

    input[length++] = (char)jsonChar;
  }

  if (length == 0) {
    free(input);
    return NULL;
  }

  input[length] = '\0';
  return input;
}

