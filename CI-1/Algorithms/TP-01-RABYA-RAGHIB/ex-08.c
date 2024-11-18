#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>

int NPT(const char* TX) {
  if (TX == NULL || strlen(TX) == 0) return 0;
  
  int count = 0;
  for (int i = 0; TX[i] != '\0'; i++) {
    if (TX[i] == '.') count++;
  }
  return count;
}

int NMT(const char* TX) {
  if (TX == NULL || strlen(TX) == 0) return 0;
  
  int count = 0;
  int in_word = 0;
  
  for (int i = 0; TX[i] != '\0'; i++) {
    if (TX[i] == ' ' || TX[i] == '.') {
      if (in_word) {
        count++;
        in_word = 0;
      }
    } else if (!in_word) {
      in_word = 1;
    }
  }
  
  return count;
}

void Txt_Tab(const char* TX, char** TCH) {
  if (TX == NULL || strlen(TX) == 0) return;
  
  int start = 0;
  int sentence_idx = 0;
  int len = strlen(TX);
  
  for (int i = 0; i <= len; i++) {
    if (TX[i] == '.' || TX[i] == '\0') {
      int sentence_len = i - start + 1;
      TCH[sentence_idx] = (char*)malloc(sentence_len + 1);
      strncpy(TCH[sentence_idx], TX + start, sentence_len);
      TCH[sentence_idx][sentence_len] = '\0';
      
      while (i < len && (TX[i+1] == ' ' || TX[i+1] == '.')) i++;
      
      start = i + 1;
      sentence_idx++;
    }
  }
}

char* Inv_Txt(const char* TX) {
  if (TX == NULL) return NULL;
  
  int num_sentences = NPT(TX);
  if (num_sentences == 0) return strdup("");
  
  char** sentences = (char**)malloc(num_sentences * sizeof(char*));
  Txt_Tab(TX, sentences);
  
  int total_len = 0;
  for (int i = 0; i < num_sentences; i++) {
      total_len += strlen(sentences[i]) + 1;  // +1 for space
  }
  
  char* result = (char*)malloc(total_len + 1);
  result[0] = '\0';
  
  for (int i = num_sentences - 1; i >= 0; i--) {
      strcat(result, sentences[i]);
      if (i > 0) strcat(result, " ");
      free(sentences[i]);
  }
  
  free(sentences);
  return result;
}
