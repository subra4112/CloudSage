# CloudSage - AI Mentor for Infrastructure-as-Code

![CloudSage Logo](assets/cloudsage_logo.png)

**CloudSage** is an intelligent analysis tool that uses AI to review and improve your Infrastructure-as-Code (IaC) files, specifically Terraform configurations. It combines multiple AI models with traditional rule-based analysis to provide comprehensive security, best practice, and quality recommendations.

## 🎯 What is CloudSage?

CloudSage is like having an AI-powered DevOps expert review your infrastructure code before you deploy it. It analyzes your Terraform files and identifies:

- **Security Risks**: Vulnerabilities that could expose your infrastructure
- **Best Practice Violations**: Code patterns that could cause operational issues
- **Quality Issues**: Problems that make your code harder to maintain

## 🏗️ Technical Architecture

### Core Components

#### 1. **AI Analysis Engine** (`analyzer/`)
- **GPT-4 Integration** (`ai_suggester.py`): Uses OpenAI's GPT-4 model to perform intelligent code analysis
  - **What is GPT-4?**: A large language model that can understand and analyze code contextually
  - **How it works**: Sends your Terraform code to GPT-4 with specific prompts asking it to identify issues
  - **Output**: Returns structured JSON with issue types, line numbers, and explanations

- **CodeBERT Analysis** (`codebert_analyzer.py`): Uses Microsoft's CodeBERT model for code classification
  - **What is CodeBERT?**: A specialized AI model trained specifically on code, based on BERT architecture
  - **BERT**: Bidirectional Encoder Representations from Transformers - a neural network architecture
  - **Purpose**: Classifies entire files as "None", "Best Practice", or "Security Risk"

#### 2. **Terraform Parser** (`terraform_parser.py`)
- **HCL2 Library**: Parses Terraform's HashiCorp Configuration Language (HCL)
- **HCL**: A declarative language used by Terraform to describe infrastructure
- **Functionality**: Breaks down Terraform files into structured blocks (resources, variables, providers, etc.)

#### 3. **Rule Engine** (`rule_engine.py`)
- **Traditional Analysis**: Hard-coded rules that check for specific patterns
- **Examples**: 
  - S3 bucket ACL (Access Control List) security checks
  - EC2 instance naming convention validation
- **ACL**: Access Control List - defines who can access what resources

#### 4. **Output Writer** (`output_writer.py`)
- **JSON Output**: Structured data format for programmatic consumption
- **Markdown Reports**: Human-readable documentation format
- **Metadata**: Additional information like timestamps, file names, issue counts

### Web Interface (`app.py`)

#### **Streamlit Framework**
- **What is Streamlit?**: A Python library for creating web applications quickly
- **Purpose**: Provides an interactive dashboard for viewing analysis results

#### **Key Features**:
1. **Interactive Dashboard**: Visual comparison between different AI models
2. **Q&A Interface**: Chat-like interface to ask questions about detected issues
3. **File Upload**: Live analysis of uploaded Terraform files
4. **Data Visualization**: Bar charts using Matplotlib
5. **Tabbed Interface**: Organized view of different report sections

### Analysis Pipeline (`run_analysis.py`)

**Orchestration Script**: Coordinates the entire analysis process
1. **File Validation**: Checks if Terraform file exists
2. **GPT-4 Analysis**: Calls OpenAI API for intelligent analysis
3. **CodeBERT Analysis**: Runs local AI model for classification
4. **Report Generation**: Creates JSON and Markdown outputs
5. **Comparison**: Combines results from different models

## 🔧 Technical Terms Explained

### **Infrastructure-as-Code (IaC)**
- **Definition**: Managing and provisioning infrastructure through code instead of manual processes
- **Benefits**: Version control, repeatability, consistency, automation
- **Examples**: Terraform, CloudFormation, Pulumi

### **Terraform**
- **Definition**: HashiCorp's open-source IaC tool
- **Purpose**: Define, plan, and create infrastructure across multiple cloud providers
- **File Format**: `.tf` files written in HCL

### **HCL (HashiCorp Configuration Language)**
- **Definition**: A declarative language for describing infrastructure
- **Syntax**: Similar to JSON but more human-readable
- **Blocks**: Resources, variables, providers, modules, outputs

### **AI Models Used**

#### **GPT-4 (Generative Pre-trained Transformer 4)**
- **Type**: Large Language Model (LLM)
- **Training**: Trained on vast amounts of text data including code
- **Capabilities**: Natural language understanding, code analysis, reasoning
- **API**: OpenAI provides API access for integration

#### **CodeBERT**
- **Type**: Specialized BERT model for code
- **BERT**: Bidirectional Encoder Representations from Transformers
- **Training**: Pre-trained on code and natural language
- **Purpose**: Understanding code semantics and context

### **Security Concepts**

#### **S3 Bucket ACL (Access Control List)**
- **Definition**: Permissions that control who can access S3 bucket contents
- **Security Risk**: `public-read` allows anyone on the internet to read files
- **Best Practice**: Use private ACLs and IAM policies for fine-grained control

#### **AMI (Amazon Machine Image)**
- **Definition**: Template for creating EC2 instances
- **Issue**: Hardcoded AMI IDs can become outdated or unavailable
- **Solution**: Use variables or data sources for dynamic AMI selection

### **Data Formats**

#### **JSON (JavaScript Object Notation)**
- **Definition**: Lightweight data interchange format
- **Structure**: Key-value pairs, arrays, nested objects
- **Use Case**: API responses, configuration files, data storage

#### **Markdown**
- **Definition**: Lightweight markup language for formatting text
- **Features**: Headers, lists, links, code blocks
- **Use Case**: Documentation, README files, reports

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**: Programming language runtime
- **pip**: Python package installer
- **OpenAI API Key**: For GPT-4 analysis (get from [OpenAI](https://platform.openai.com/))

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/CloudSage.git
   cd CloudSage
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   # Create .env file
   echo "OPENAI_API_KEY=your_api_key_here" > .env
   ```

### Usage

#### **1. Run Analysis Pipeline**
```bash
python run_analysis.py
```
This will analyze the example Terraform file and generate reports.

#### **2. Launch Web Interface**
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501` to view the interactive dashboard.

#### **3. Analyze Your Own Files**
- Upload `.tf` files through the web interface
- Or modify `run_analysis.py` to point to your Terraform files

## 📊 Example Analysis Output

### **GPT-4 Analysis Results**
```json
{
  "issues_detected": [
    {
      "type": "Security Risk",
      "line": 8,
      "message": "S3 bucket has public-read ACL which can expose sensitive data to the public."
    },
    {
      "type": "Best Practice",
      "line": 17,
      "message": "Hardcoded AMI ID can lead to issues if the AMI is deregistered or deleted."
    }
  ]
}
```

### **CodeBERT Classification**
```json
{
  "issues_detected": [
    {
      "type": "None",
      "line": "N/A",
      "message": "CodeBERT classified the file as 'None'"
    }
  ]
}
```

## 🛠️ Project Structure

```
CloudSage/
├── analyzer/                 # Core analysis modules
│   ├── ai_suggester.py      # GPT-4 integration
│   ├── codebert_analyzer.py # CodeBERT model
│   ├── terraform_parser.py  # HCL parsing
│   ├── rule_engine.py       # Traditional rules
│   └── output_writer.py     # Report generation
├── app.py                   # Streamlit web interface
├── run_analysis.py          # Analysis pipeline
├── examples/                # Sample Terraform files
│   └── main.tf             # Example infrastructure
├── outputs/                 # Analysis results
│   ├── gpt4_main_tf.json   # GPT-4 analysis output
│   ├── codebert_main_tf.json # CodeBERT output
│   └── comparison_report.md # Combined report
├── assets/                  # UI assets
│   └── cloudsage_logo.png  # Project logo
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔒 Security Considerations

### **API Key Management**
- **Current Issue**: OpenAI API key is hardcoded in the source code
- **Security Risk**: Exposes API key in version control
- **Solution**: Use environment variables or secure key management

### **Best Practices**
- Never commit API keys to version control
- Use `.env` files for local development
- Implement proper key rotation policies
- Consider using Azure Key Vault or AWS Secrets Manager for production

## 🎯 Use Cases

### **1. DevOps Teams**
- **Pre-commit Analysis**: Check Terraform changes before deployment
- **Code Review**: Automated security and quality checks
- **Learning Tool**: Understand IaC best practices

### **2. Security Teams**
- **Compliance Auditing**: Ensure infrastructure meets security standards
- **Risk Assessment**: Identify potential vulnerabilities
- **Policy Enforcement**: Validate adherence to security policies

### **3. Development Teams**
- **Quality Assurance**: Catch issues early in development
- **Best Practice Learning**: Understand proper IaC patterns
- **Consistency**: Maintain coding standards across teams

## 🔮 Future Enhancements

### **Planned Features**
- **Multi-file Analysis**: Support for entire Terraform modules
- **Custom Rules**: User-defined security and quality rules
- **CI/CD Integration**: REST API for pipeline integration
- **Cost Analysis**: Infrastructure cost optimization recommendations
- **Compliance Mapping**: Map findings to specific frameworks (CIS, NIST)

### **Technical Improvements**
- **Enhanced CodeBERT**: Fine-tune model for better Terraform analysis
- **Batch Processing**: Analyze multiple files simultaneously
- **Caching**: Improve performance with result caching
- **Database Integration**: Store analysis history and trends

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### **Areas for Contribution**
- **New AI Models**: Integrate additional analysis models
- **Rule Development**: Add more security and quality rules
- **UI Improvements**: Enhance the web interface
- **Documentation**: Improve guides and examples
- **Testing**: Add comprehensive test coverage

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI**: For providing GPT-4 API access
- **Microsoft**: For the CodeBERT model
- **HashiCorp**: For Terraform and HCL
- **Streamlit**: For the web framework
- **Transformers**: For the Hugging Face library

## 📞 Support

- **Issues**: Report bugs and request features on [GitHub Issues](https://github.com/yourusername/CloudSage/issues)
- **Discussions**: Join community discussions on [GitHub Discussions](https://github.com/yourusername/CloudSage/discussions)
- **Documentation**: Check our [Wiki](https://github.com/yourusername/CloudSage/wiki) for detailed guides

---

**Made with ❤️ for the DevOps community**

*CloudSage - Your AI Mentor for Infrastructure-as-Code*