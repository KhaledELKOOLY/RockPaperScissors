import random
import os
from enum import Enum
from dataclasses import dataclass




class enGameChoice(Enum):
    Stone = 1
    Paper = 2
    Scissors = 3

class enWinner(Enum):
    Playerl = 1
    Computer = 2
    Draw = 3


class stRoundInfo:
    RoundNumber = 0
    PlayerlChoice : enGameChoice
    ComputerChoice : enGameChoice
    Winner : enWinner
    WinnerName = ""


class stGameResults:
    GameRounds = 0
    PlayerlWinTimes = 0
    ComputerWintimes = 0
    DrawTimes = 0
    GameWinner : enWinner
    WinnerName = ""


def RandomNumber(From , To):
    return random.randint(From , To)

def GetComputerChoice():
    return enGameChoice(RandomNumber(1,3))


def WhoWonTheRound(RoundInfo:stRoundInfo):
    if RoundInfo.PlayerlChoice == RoundInfo.ComputerChoice:
        return enWinner.Draw
    
    if RoundInfo.PlayerlChoice == enGameChoice.Stone:
        if RoundInfo.ComputerChoice == enGameChoice.Paper:
            return enWinner.Computer
        else:
            return enWinner.Playerl
    elif RoundInfo.PlayerlChoice == enGameChoice.Paper:
        if RoundInfo.ComputerChoice == enGameChoice.Scissors:
            return enWinner.Computer
        else:
            return enWinner.Playerl
    elif RoundInfo.PlayerlChoice == enGameChoice.Scissors:
        if RoundInfo.ComputerChoice == enGameChoice.Stone:
            return enWinner.Computer
        else:
            return enWinner.Playerl
        

def WhoWonTheGame(PlayerlWinTimes, ComputerWinTimes):
    if PlayerlWinTimes > ComputerWinTimes:
        return enWinner.Playerl
    elif ComputerWinTimes > PlayerlWinTimes:
        return enWinner.Computer
    else:
        return enWinner.Draw
    

    
def ChoiceName(Choice:enGameChoice):
    arrGameChoices = ["Stone", "Paper", "Scissors"]
    return arrGameChoices[Choice.value - 1]



def WinnerName(Winner:enWinner):
    arrWinnerName = ["Playerl", "Computer", "No Winner"]
    return arrWinnerName[Winner.value - 1]


def ReadPlayerlChoice():
    while True:
        try:
            Choice = int(input("\nYour Choice: [1]:Stone, [2]:Paper, [3]:Scissors?"))
            if 1 <= Choice <= 3:
                return enGameChoice(Choice)
            else:
                print("اختار رقم من 1 ل 3 بس")
        except:
            print("لازم تدخل رقم مش حرف")





def FillGameResults(GameRounds, PlayerlWinTimes, ComputerWinTimes, DrawTimes):
    GameResults = stGameResults()

    GameResults.GameRounds = GameRounds
    GameResults.PlayerlWinTimes = PlayerlWinTimes
    GameResults.ComputerWintimes = ComputerWinTimes
    GameResults.DrawTimes = DrawTimes
    GameResults.GameWinner = WhoWonTheGame(PlayerlWinTimes, ComputerWinTimes)
    GameResults.WinnerName = WinnerName(GameResults.GameWinner)
    return GameResults

    



def PrintRoundResults(RoundInfo:stRoundInfo):
    print("\n__________Round [" , RoundInfo.RoundNumber, "]__________\n\n")
    print("Player1 Choice: " , ChoiceName(RoundInfo.PlayerlChoice) ,"\n")
    print("Computer Choice: ", ChoiceName(RoundInfo.ComputerChoice), "\n")
    print("Round Winner   : [", RoundInfo.WinnerName, "]\n")
    print("___________________________________\n")


def PlayGame(HowManRounds):
    RoundInfo = stRoundInfo()
    PlayerlWinTimes = 0 ; ComputerWinTimes = 0; DrawTimes = 0
    GameRound = 1

    for GameRound in range(1,HowManRounds + 1):
        print("\nRound [", GameRound ,"] bagins:\n")
        RoundInfo.RoundNumber = GameRound
        RoundInfo.PlayerlChoice = ReadPlayerlChoice()
        RoundInfo.ComputerChoice = GetComputerChoice()
        RoundInfo.Winner = WhoWonTheRound(RoundInfo)
        RoundInfo.WinnerName = WinnerName(RoundInfo.Winner)
        if RoundInfo.Winner == enWinner.Playerl:
            PlayerlWinTimes += 1
        elif RoundInfo.Winner == enWinner.Computer:
            ComputerWinTimes += 1
        else:
            DrawTimes += 1
        PrintRoundResults(RoundInfo)
        
    
    return FillGameResults(HowManRounds,PlayerlWinTimes,ComputerWinTimes,DrawTimes)




def ReadHowManyRounds():
    GameRounds = 1
    while GameRounds <= 1 or GameRounds > 10:
        GameRounds = int(input("How Many Round 1 to 10 ? \n"))
    return GameRounds



def ShowGameOverScreen():
    print("                    ___________________________________________________________\n")
    print("                                     +++ G a m e  O v e r +++\n")
    print("                    ____________________________________________________________\n")



def ShowFinalGameResults(GameResult:stGameResults):
    print("                    ____________________[Game Results]__________________________\n\n")
    print("                    Game Rounds          : ", GameResult.GameRounds, "\n")
    print("                    Playerl Won times    : ", GameResult.PlayerlWinTimes, "\n")
    print("                    Computer Won times   : ", GameResult.ComputerWintimes, "\n")
    print("                    Draw time            : ", GameResult.DrawTimes, "\n")
    print("                    Final Winner         : ", GameResult.WinnerName)
    print("                    ____________________________________________________________")

def StartGame():
    
    PlayAgain = 'Y'
    while PlayAgain == 'Y' or PlayAgain == 'y':
        os.system('cls' if os.name == 'nt' else 'clear')
        GameResults:stGameResults = PlayGame(ReadHowManyRounds())
        ShowGameOverScreen()
        ShowFinalGameResults(GameResults)
        PlayAgain = input("\nDo you want to play again? (Y/N): ")



StartGame()
        

        
    

    


    
    

