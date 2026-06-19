# Precision Metric Manager For Two Different Factsets


## 🗄️ Structure

> The whole project is integrated in python consisting of 2 subcomponents:
>
> - [app](app): handles all Flask and endpoint logic
> - [precision_metric](precision_metric): handles business logic evaluating metrics
> The business logic of the precision_metric was modelled in [Miro](https://miro.com/app/board/uXjVKVtoaGs=/) as well as
> complex functions were documented in detail in the code.
> The Miro link includes activity diagrams and a detailed descriptions for most parts of the code.  
> "Precision Metric between two Factsets" describes the whole process of creating a metric.  
> "tokenize" in the Miro Board describes the "tokenize" function that can be found [here](precision_metric/normalization.py).  
> "compare s1_tokens with s2_tokens" in the Miro Board describes the function compare_groups that can be found [here](precision_metric/metric_evaluation.py).  
> 

## 🖇️ Dependencies

All dependencies can be found in the [requirements.txt](requirements.txt) folder.


## 🚀  Installation

> Clone the repository to an environment that has python installed  
> To install dependencies, use `pip install -r requirements.txt`.  
> After that just execute the run.py file either in the environment or
> on the command line go to the path of the run.py file and type `python run.py`.  
> Now the endpoint is available at `127.0.0.1:5000`.

 
## 🎈 Usage

When uploading both files before clicking on "Compare Files" use a Browser Mod Header Extension and change the Header to application/json to receive the json answer if needed. With the Default Header
 a more readable HTML structure with a pandas table is shown. The endpoint is also usable through the command line with the following line:  
`curl -X POST http://127.0.0.1:5000/upload -H "Accept: application/json" -F "file1=@data.json;type=application/json" -F "file2=@data2.json;type=application/json"` - for the JSON Response  
`curl -X POST http://127.0.0.1:5000/upload -F "file1=@./data.json;type=application/json" -F "file2=@./data2.json;type=application/json"` - for the HTML Response  
`file2=@data.json` - needs to be the path to the actual json file (locate the cmd to the actual file location beforehand)     
`type=application/json` - assign the type to it because it does not do it automatically, even when it is a json file.  
For testing purposes all files in [example_data](example_data) and [test_data](test_data) can be used. The test data is
sorted by [movies](test_data/movie) and [books](test_data/book). For each of them there are 10 comparable facts that can be evaluated with this metric.
## 🖼️ Visuals

![Startpage](doc/diagrams/startpage.PNG)  
![Result](doc/diagrams/similarity_html.PNG)  
![Result-json](doc/diagrams/similarity_json.PNG)  


## 🛠️  Troubleshooting

1. Make sure Python is installed
2. Make sure you installed all libaries from the [requirements.txt](requirements.txt)


