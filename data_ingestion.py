import numpy as np
import pandas as pd 
import re
def spring_2025_data(file_path):
    #function that ingests the formatted spring 2025 data
    data = pd.read_csv(file_path)
    piece_runtime = {}#dictionary from piece name --> runtime
    piece_names = {}#dictionary from piece name --> performers
    seniors = set([])#set of seniors
    for _, entry in data.iterrows():
        performers = entry['Performers'].split("\n")
        piece_and_time = entry['Piece']

        #get the runtime from the piece and time
        semicolon_idx = piece_and_time.find(":")
        performance_seconds = int(piece_and_time[semicolon_idx + 1: semicolon_idx + 3])
        performance_minutes = int(piece_and_time[semicolon_idx - 1])
        piece_runtime[piece_and_time] = 60 * performance_minutes + performance_seconds

        #get the performers for the piece
        piece_names[piece_and_time] = []
        for performer in performers:
            if(performer == ""):
                continue
            else:
                first_comma = performer.find(",")
                name = performer[:first_comma]#name always comes first
                info = performer[first_comma:]

                #parse the name using regex
                name = re.sub(r'\d+. ', '', name)
                piece_names[piece_and_time].append(name)

                year_start = info.find("20")
                #if year not given, assume not senior
                if(year_start == -1):
                    continue
                else:
                    year = info[year_start + 2: year_start + 4]
                    if(int(year) == 25):
                        seniors.add(name)
    return piece_runtime, piece_names, seniors

def fall_2025_data(file_path):
    #function that ingests the formatted fall 2025 data
    data = pd.read_csv(file_path)
    piece_runtime = {}#dictionary from piece name --> runtime
    piece_names = {}#dictionary from piece name --> performers
    seniors = set([])#set of seniors
    for _, entry in data.iterrows():
        
        performers = entry['Performers'].split("\n")
        piece = entry['Piece Name']
        time = entry['Time']
        #get the runtime from the piece and time
        piece_runtime[piece] = time

        #get the performers for the piece
        piece_names[piece] = []
        for performer in performers:
            if(performer == ""):
                continue
            else:
                info = performer.split(",")
                name = info[0]
                year = info[1]
                piece_names[piece].append(name)
                if(float(year) == 2026):
                    seniors.add(name)
    return piece_runtime, piece_names, seniors