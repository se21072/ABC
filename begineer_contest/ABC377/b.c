#include <stdio.h>
int main()
{
    int counter = 0;
    char board[9][9];
    int board2[9][9] = {0};
    for (int i = 0; i < 8; i++)
    {
        for (int j = 0; j < 9; j++)
        {
            board[i][j] = getchar();
        }
        // putchar('\n');
    }
    // putchar('\n');
    for(int i = 0;i < 8;i++){
        for(int j = 0;j < 8;j++){
            if (board[i][j] == '#')
            {
                for (int a = 0; a < 8; a++)
                {
                    for (int b = 0; b < 8; b++)
                    {
                        board2[i][b] = 1;
                    }
                    board2[a][j] = 1;
                }
            }
        }
    }
    for (int i = 0; i < 8; i++)
    {
        for (int j = 0; j < 8; j++)
        {
            if (board2[i][j] == 0)
                counter++;
            // printf("%d", board2[i][j]);
        }
        // putchar('\n');
    }
    printf("%d", counter);
}