# Minesweeper AI – 

## Project Title
Minesweeper AI Game

## Brief Description
This project implements the classic Minesweeper game in Python and introduces an AI that can play the game autonomously using logical inference. Players can either play manually or let the AI make decisions to uncover safe cells and avoid mines.

## Problem Statement
The challenge is to build a Minesweeper game and implement an AI capable of making informed moves. The AI must reason about which cells are safe and which contain mines, updating its knowledge base as the game progresses to maximize its chance of winning.

## Dataset
No external datasets are used. The game grid is generated dynamically with random mine placement.

## Technology Stack
- *Python 3* – for game logic and AI implementation  
- *Pygame* – for graphical interface (via runner.py)  
- *Logic & AI Concepts* – implemented using sets and knowledge inference  

## Project Structure
- minesweeper.py – Contains the game logic and AI implementation  
  - *Minesweeper class* – Handles game setup, grid, and mine placement  
  - *Sentence class* – Represents logical statements about the game board  
  - *MinesweeperAI class* – Implements AI reasoning to make safe moves and infer mines  
- runner.py – Graphical interface to run and visualize the game  

## How It Works
1. *Game Initialization* – A board with randomly placed mines is created.  
2. *AI Knowledge Base* – Tracks moves made, known safe cells, and known mines.  
3. *Move Inference* – AI uses logical sentences to infer which cells are safe or mines.  
4. *Gameplay* – Players can click cells manually, or the AI can make safe or random moves until the game is won or lost.

## How to Run
1. Make sure Python 3 and Pygame are installed.  
   ```bash
   pip install pygame
