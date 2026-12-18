# Dijkstra Route Tracer

## Project Overview

A terminal tool that traces how shortest paths emerge in a directed graph. Adapted from a Python data structures exercise.

## Features

- Inspect tentative distances and predecessors after each step.
- Reconstruct a weighted route or detect an unreachable destination.
- Validate edge endpoints and reject negative weights.

## Tech Stack

Python 3.10+ standard library.

## Project Structure

route.py implements the algorithm and terminal interface. example.txt is a synthetic graph. test_route.py covers edge cases.

## Installation and Usage

    python route.py example.txt 1 4
    python -m unittest -v

The first line specifies the vertex count. Each remaining line contains three integers for source, destination and cost. Vertex numbering starts at 1.

## Methodology and Architecture

The original matrix and minimum-distance scan are retained. Each iteration settles the closest unvisited vertex. The predecessor chain yields the final route. Time and storage are both quadratic in vertex count. This edition replaces expression evaluation with integer parsing and handles disconnected graphs.

## Results

For the included graph, the shortest route from 1 to 4 goes through 3 and 2, with total cost 6.

Five unit tests cover directionality, indirect routes, zero-cost parallel edges, identical endpoints and invalid edges.
