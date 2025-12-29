# AVGE-small-ensemble-algorithm

This repository details the algorithm that is used by the Small Ensemble Committee to choose a setlist, prioritizing diversity in group members while abiding by a set runtime and other possible constraints that the Small Ensemble Committee decides to add.

The diversity of a setlist is calculated via a scoring function:
(# unique seniors) * 200 + (# unique non-seniors) * 100 + (tiebreaking ? (sum of # performers in each small ensemble in the setlist) : 0)