#include <stdio.h>
int main(){
	int squaresize,pieceN;
	int pieceplace[200000][2];
	int board[100][100] = {0};
	scanf("%d %d",&squaresize,&pieceN);
	for(int i = 0;i < pieceN;i++){
		scanf("%d %d",&pieceplace[i][0],&pieceplace[i][1]);
		// printf("%d %d\n",pieceplace[i][0],pieceplace[i][1]);
	}
}
int knight(int knightpositionX,int knightpositionY,int board[][]){
	int x = knightpositionX;
	int y = knightpositionY;
	board[x - 2][y - 1] = 1;
	board[x - 1][y - 2] = 1;
	board[x + 2][y + 1] = 1;
	board[x + 1][y + 2] = 1;
	board[x - 2][y + 1] = 1;
	board[x - 1][y + 2] = 1;
	board[x + 2][y - 1] = 1;
	board[x + 1][y - 2] = 1;
}