# Performance Monitor

A mini-project showing how to use Python decorators and generators.

## Features

* @timeit → measure and print function runtime
* @retry(n, delay) → retry a function if it fails
* Chaining decorators → see how order (@timeit @retry vs @retry @timeit) changes behavior
* Generator → read\_large\_file(path) reads big files lazily, line by line

## Structure

perf\_monitor/
├── **init**.py
├── decorator.py   (decorators)
├── generator.py   (generator)
├── cli.py         (demos)
└── README.md

## Usage

Run the demo with: python cli.py
Use the generator by importing read\_large\_file and looping over its lines.