# Architecture Documentation

## System Overview

The Intelligent Accessibility Assistant (IAA) is built on a modular, plugin-based architecture that separates concerns and enables extensibility.

## Core Architecture Principles

1. **Separation of Concerns**: Testing logic, AI enhancement, and reporting are independent
2. **Plugin Architecture**: New modules can be added without modifying core code
3. **Async-First**: All testing operations are asynchronous for performance
4. **Type Safety**: Full type hints throughout the codebase
5. **Privacy-First**: Offline mode by default, no external dependencies required

## Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         CLI Layer                            │
│                        (cli.py)                              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Orchestration Layer                       │
│                  (AccessibilityEngine)                       │
└────────────┬────────────────────────────┬───────────────────┘
             │                            │
             ▼                            ▼
┌────────────────────────┐    ┌──────────────────────────────┐
│   Testing Modules      │    │    AI Enhancement Layer      │
│                        │    │                              │
│  • WebModule           │    │  • AIExplainer               │
│  • MobileModule        │    │  • AIFixer                   │
│  • DesktopModule       │    │  • ScreenReaderSimulator     │
│  • CustomModules       │    │  • VisionAnalyzer            │
└────────────┬───────────┘    └──────────────┬───────────────┘
             │                               │
             └───────────┬───────────────────┘
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      Data Models                             │
│            (AccessibilityIssue, TestResult)                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Reporting Layer                           │
│              (JSON, HTML, Markdown)                          │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

1. **Input**: User provides target URL/path via CLI
2. **Module Execution**: Engine runs all registered modules
3. **Issue Collection**: Each module returns list of AccessibilityIssue objects
4. **AI Enhancement**: Optional AI layer enriches issues with explanations/fixes
5. **Aggregation**: Engine combines all issues into TestResult
6. **Reporting**: Reporter generates output in requested format
7. **Exit**: CLI returns appropriate exit code for CI/CD

## Module Interface

All testing modules implement the `AccessibilityModule` abstract base class:

```python
class AccessibilityModule(ABC):
    @abstractmethod
    async def run(self, target: str) -> List[AccessibilityIssue]:
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        pass
```

This enables:
- Hot-swappable modules
- Independent testing
- Easy extensibility
- Parallel execution (future)

## AI Enhancement Architecture

The AI layer is **optional** and **privacy-preserving**:

### Offline Mode (Default)
- Rule-based explanations from curated knowledge base
- Template-based code fixes
- No external API calls
- Zero latency
- Complete privacy

### Online Mode (Optional)
- Integration with LLM APIs (OpenAI, Anthropic, local models)
- Context-aware explanations
- Intelligent code remediation
- Requires API key
- Data masking for sensitive information

## Security Considerations

1. **Data Masking**: PII is masked before AI processing
2. **Sandboxing**: Browser automation runs in isolated context
3. **No Credential Storage**: API keys via environment variables only
4. **Audit Logging**: All AI interactions are logged
5. **Offline Default**: No external calls without explicit opt-in

## Extensibility Points

### Custom Testing Modules
Create new modules for:
- Desktop applications (Electron, Qt)
- Mobile apps (iOS, Android)
- PDFs
- Video players
- Custom frameworks

### Custom AI Providers
Integrate new AI services:
- Local LLMs (Ollama, LM Studio)
- Enterprise AI (Azure OpenAI, AWS Bedrock)
- Custom models

### Custom Reporters
Add new output formats:
- SARIF for security tools
- VPAT templates
- Compliance reports
- Dashboard APIs

## Performance Considerations

- **Async Operations**: All I/O is non-blocking
- **Resource Cleanup**: Browsers/drivers properly disposed
- **Batch Processing**: Multiple pages can be tested in sequence
- **Caching**: AI responses can be cached (future)

## Testing Strategy

- **Unit Tests**: Each module tested independently
- **Integration Tests**: End-to-end CLI testing
- **Fixture-Based**: Sample HTML files for consistent testing
- **Mock AI**: AI layer mocked for deterministic tests

## Deployment Options

1. **CLI Tool**: Direct installation via pip
2. **Docker Container**: Isolated environment with browsers
3. **GitHub Action**: Pre-built action for CI/CD
4. **Lambda Function**: Serverless accessibility testing
5. **Web Service**: REST API wrapper (future)
