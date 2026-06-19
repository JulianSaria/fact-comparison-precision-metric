# P2 - Adaptive Precision Metric Manager for Fact Comparison - Julian Saria

## Description

This project implements a precision metric for comparing structured facts, 
with a focus on books and movies. It generates a JSON-formatted result file for further processing 
and provides an HTML UI for a clearer visual representation of the comparison results.

## Structure


```
.
├── src                                     # "source" files to build and develop the project.
│   ├── app                                 # code for a Flask-Application
│   │   ├──  static                         # static files containing css
│   │   │   └── styles.css                  # styles for the html-page
│   │   ├── templates                       # templates for the html page created by Flask
│   │   │   ├── index.html                  # default html page displayed on the default port
│   │   │   └── result.html                 # html page displaying the resulting metrics
│   │   ├── __init__.py                     # init file for creating a Flask App
│   │   └── endpoints.py                    # endpoints of the Flask App    
│   ├── example_data                        # data used to test and develop the application.
│   │   ├── data.json                       # data from Robocop from www.filmstarts.de
│   │   ├── data2.json                      # data from Robocop from www.imdb.com    
│   │   └── jsonCreate.py                   # creates both JSON-Files in the repository
│   ├── JSON_response                       # showcases a JSON-response
│   │   ├── response.md                     # detailled explanation of the JSON-keys
│   │   └── result.json                     # the JSON-File that results from the example_data
│   ├── precision_metric                    # includes all code for creating a precision metric
│   │   ├── comparision_functions.py        # defines functions for every fact or key of the factsets
│   │   ├── helper_constants.py             # constants that are used in other places of the metric calculation
│   │   ├── helper_functions.py             # functions that are used in other places of the metric calculation
│   │   ├── metric_evaluation.py            # evaluates metrics by comparing groups of Tokens from two lists
│   │   ├── metrics.py                      # defines every metric that is going to be used for evaluation
│   │   ├── normalization.py                # normalizes a json input into Tokens
│   │   └── transformations.py              # transformations that are used in the endpoint to extract metrics
│   ├── test_data                           # includes all test data that can be used for testing the results
│   │   ├── book                            # directory with book test data, choose 2 datasets from the same book for comparing
│   │   └── movie                           # directory with movie test data, choose 2 datasets from the same movie for comparing
│   ├── README.md                           # detailled README about the structure
│   ├── requirements.txt                    # requirements that have to be installed to be able to run the application
│   └── run.py                              # main file to execute to run the Flask App
└── README.md                               # this file

```

## Organizational


> Communications and documentation is done via MS Teams and live meetings. See documentation there for status reports and other documents. Recurrent meeting were scheduled as needed, minutes of those can be found in the meeting minutes issues.

## Environment

> This project has been developed mainly on Windows 10 64bit using PyCharm and python. 
> More details can be found in [src/README.md](src/README.md)

## Footnote

This notebook serves for the purposes of P2 project dealing with a Precision Metric Manager at the University Of Vienna in the summer semester 2024.

Author: Julian Saria
