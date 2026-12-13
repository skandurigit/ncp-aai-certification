# Troubleshooting

> Module 07: Monitoring and Maintenance — exam weight 7%.

### 5.1 High Latency Diagnosis

```mermaid
graph TD
    Start[High Latency Detected] --> CheckLoad{High Load?}
    
    CheckLoad -->|Yes| ScaleUp[Scale Up Resources]
    CheckLoad -->|No| CheckModel{Model Issue?}
    
    CheckModel -->|Yes| OptimizeModel[Optimize with TensorRT-LLM]
    CheckModel -->|No| CheckRetrieval{Slow Retrieval?}
    
    CheckRetrieval -->|Yes| OptimizeIndex[Optimize Vector Index]
    CheckRetrieval -->|No| CheckNetwork{Network Issue?}
    
    CheckNetwork -->|Yes| FixNetwork[Check Network Config]
    CheckNetwork -->|No| ProfileCode[Profile Code]
```

### 5.2 Low Accuracy Diagnosis

```mermaid
graph TD
    Start[Low Accuracy] --> CheckData{Data Quality?}
    
    CheckData -->|Poor| ImproveData[Improve Training Data]
    CheckData -->|Good| CheckRetrieval{Retrieval Quality?}
    
    CheckRetrieval -->|Poor| FixRetrieval[Tune Retrieval Parameters]
    CheckRetrieval -->|Good| CheckPrompt{Prompt Quality?}
    
    CheckPrompt -->|Poor| ImprovePrompt[Refine Prompts]
    CheckPrompt -->|Good| CheckModel{Model Capability?}
    
    CheckModel -->|Insufficient| UpgradeModel[Use Larger Model]
```

---
