# Application Overview and Objectives

## Application Overview

The aim of this project is to create a Precision Metric on facts that are stored in the FactCheck DB. With this metric facts should be made comparable by dividing them in matching, uncertain or conflicting facts. There should exists multiple metrics that apply to certain szenarios, like different entities or different user needs.
## Objectives

1. It should compare facts from the FactCheck DB with a rule based metric based on entities.
2. A machine learning approach is cconsiderable if the rule based metric does not perform well.
3. It should organize them into matching, uncertain and conflicting facts.


# Use Cases


1. Determine with a Precision Metric on how accurate a fact is.
2. Identifying inconsistencies or errors in data and showing conflicts between conflicting entries.


## Roles and Actors

User

## Use Case Diagrams

![Use-Case-Digramm](use_case.png)

## Textual Use Case Descriptions


| Category              | Entry            |
| --------------------- | ---------------- |
| Use Case ID           |                1 |
| Title                 |  Determine with a Precision Metric on how accurate a fact is |
| Scope                 |                  |
| Short Description     |  When seeing facts on a webpage there should be a precision metric that shows additional information about facts                   |
| Precondition          |  enough comparable facts stored in DB |
| Actors                |  User                |
| Trigger               |  User input or automatically |
| Main Success Scenario |  1. user clicks on a fact  <br> 2. user selects Metric <br> 3. based on Metric different outputs are calculated.             |
| Success Guarantees    | enough comparable facts are stored in FactDB|
| Exceptions            | 1. not enough facts, state that no comparision is possible |
| Issues/Comments       |                  |

| Category              | Entry            |
| --------------------- | ---------------- |
| Use Case ID           |                2 |
| Title                 |  Identifying inconsistencies or errors in data and showing conflicts between conflicting entries. |
| Scope                 |                  |
| Short Description     |  After applying a precision metric show if facts are confliction, uncertain or matching |
| Precondition          |  enough comparable facts stored in DB |
| Actors                |  User                |
| Trigger               |   |
| Main Success Scenario |  1. based on Metric it is shown if the fact is conflicting or matching  <br> 2. the conflicting facts are displayed       <br>    |
| Success Guarantees    | enough comparable facts are stored in FactDB|
| Exceptions            | 1. not enough facts, state that no comparision is possible |
| Issues/Comments       |                  |


# Architecture

## Overview

The main components for this application are  
1. Json File Extraction: Extracts Json Files and iterates through the Entities, where it calls specific defined functions
2. Tokenization: A Normalization approach of every Entry of the Json File
3. Metrics: Metrics operate on Tokens and evaluate them
4. Metric Analysis: A view for the user to see where which metric was used with which success

![Component Diagramm](component_diagramm.png)


# Project Management

## Milestones and Schedules

01.03.2024 - 20.03.2024 topic finding

21.03.2024 - 12.04.2024 thinking about ideas for creating a Precision Metric

13.04.2024 - 24.04.2024 look into the FackCheckDB, test it

25.04.2024 - 06.05.2024 implementing a first draft of Rule Based Precision Metric

07.05.2024 - 27.05.2024 evaluation and improvement of the Metric

28.05.2024 - 30.06.2024 spare depending on the previous results


