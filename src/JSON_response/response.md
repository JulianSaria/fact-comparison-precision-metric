**Json Response**

**Root keys**:

**compared_facts**: facts that have been compared of both factsets  
**local_missing_facts**: facts that are only available in the remote file, but missing in the local file.  
**remote_missing_facts**: facts that are only available in the local file, but missing in the remote file.  
**not_compared_facts**: facts that exist in both files but no precision metric was provided.

Every root key then contains multiple key names that describe the facts, e.g. **name**, **actor**  

These keys are then build with the following components:  
**local_leftover_facts**: facts that are leftover in the local file when trying to match metrics  
**metrics**: metrics that compare two values of a fact  
**remote_leftover_facts**: facts that are leftover in the remote file when trying to match metrics

**metrics** consist of the following keys:  
**entity**: Two possibilities:  
            - *default* means the original key had no depth -> name: "Max"   
            - *placeholder* means the original key had depth name: {placeholder: "Max"}      
**metric**:  The metric that has been used between the two values  
**value_1**: The value of the local file  
**value_2**: The value of the remote file  
**value_metric**: The value of the metric between 0 and 1.  

A example structure of a result.json file looks like this:  
```
.
├── compared_facts                             
│   ├── actor                                    
│   │   ├── local_leftover_facts                
│   │   ├── metrics         
│   │   │   ├── entity
│   │   │   ├── metric
│   │   │   ├── value_1
│   │   │   ├── value_2  
│   │   │   ├── value_metric                   
│   │   └── remote_leftover_facts
├── local_missing_facts                        
│   ├── name 
│   │   ├── local_leftover_facts                            
│   │   ├── metrics         
│   │   │   ├── entity
│   │   │   ├── metric
│   │   │   ├── value_1
│   │   │   ├── value_2  
│   │   │   ├── value_metric                    
│   │   └── remote_leftover_facts
├── remote_missing_facts                          
│   ├── director 
│   │   ├── local_leftover_facts                             
│   │   ├── metrics         
│   │   │   ├── entity
│   │   │   ├── metric
│   │   │   ├── value_1
│   │   │   ├── value_2  
│   │   │   ├── value_metric                  
│   │   └── remote_leftover_facts
├── not_compared_facts                          
│   ├── aggregate_rating 
│   │   ├── local_leftover_facts                               
│   │   ├── metrics         
│   │   │   ├── entity
│   │   │   ├── metric
│   │   │   ├── value_1
│   │   │   ├── value_2  
│   │   │   ├── value_metric          
│   │   └── remote_leftover_facts
```

Local missing facts will only contain data in the remote_leftover_facts.  
Remote missing facts will only contain data in the local_leftover_facts.  
Not compared facts will contain data in both remote_leftover_facts and local_leftover_facts.  