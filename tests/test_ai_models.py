import pytest
import os
from unittest.mock import patch, MagicMock
from analyzer.ai_suggester import analyze_with_gpt4


class TestAISuggester:
    """Test AI-powered analysis functionality."""
    
    @patch('analyzer.ai_suggester.client')
    def test_analyze_with_gpt4_success(self, mock_client):
        """Test successful GPT-4 analysis."""
        # Mock the OpenAI API response
        mock_response = MagicMock()
        mock_response.choices[0].message.content = '''
        [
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
        '''
        mock_client.chat.completions.create.return_value = mock_response
        
        # Mock file reading
        test_content = '''
        resource "aws_s3_bucket" "test" {
          bucket = "test-bucket"
          acl    = "public-read"
        }
        '''
        
        with patch("builtins.open", mock_open(read_data=test_content)):
            result = analyze_with_gpt4("test.tf")
            
            assert len(result) == 2
            assert result[0]["type"] == "Security Risk"
            assert result[1]["type"] == "Best Practice"
            assert "public-read" in result[0]["message"]
    
    @patch('analyzer.ai_suggester.client')
    def test_analyze_with_gpt4_api_error(self, mock_client):
        """Test GPT-4 analysis with API error."""
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        
        with patch("builtins.open", mock_open(read_data="test content")):
            result = analyze_with_gpt4("test.tf")
            
            # Should return empty list on error
            assert result == []
    
    @patch('analyzer.ai_suggester.client')
    def test_analyze_with_gpt4_invalid_json(self, mock_client):
        """Test GPT-4 analysis with invalid JSON response."""
        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Invalid JSON response"
        mock_client.chat.completions.create.return_value = mock_response
        
        with patch("builtins.open", mock_open(read_data="test content")):
            with pytest.raises(json.JSONDecodeError):
                analyze_with_gpt4("test.tf")
    
    def test_analyze_with_gpt4_file_not_found(self):
        """Test GPT-4 analysis with non-existent file."""
        with pytest.raises(FileNotFoundError):
            analyze_with_gpt4("nonexistent.tf")


class TestCodeBERTAnalyzer:
    """Test CodeBERT analysis functionality."""
    
    def test_codebert_analyzer_initialization(self):
        """Test CodeBERT analyzer initialization."""
        from analyzer.codebert_analyzer import CodeBERTAnalyzer
        
        # Mock the transformers imports to avoid downloading models in tests
        with patch('analyzer.codebert_analyzer.RobertaTokenizer') as mock_tokenizer:
            with patch('analyzer.codebert_analyzer.RobertaForSequenceClassification') as mock_model:
                with patch('analyzer.codebert_analyzer.torch') as mock_torch:
                    mock_torch.argmax.return_value.item.return_value = 1
                    
                    analyzer = CodeBERTAnalyzer()
                    
                    # Verify initialization
                    assert analyzer.label_map[0] == "None"
                    assert analyzer.label_map[1] == "Best Practice"
                    assert analyzer.label_map[2] == "Security Risk"
    
    def test_codebert_analyze(self):
        """Test CodeBERT analysis."""
        from analyzer.codebert_analyzer import CodeBERTAnalyzer
        
        test_code = '''
        resource "aws_s3_bucket" "test" {
          bucket = "test-bucket"
          acl    = "private"
        }
        '''
        
        with patch('analyzer.codebert_analyzer.RobertaTokenizer') as mock_tokenizer:
            with patch('analyzer.codebert_analyzer.RobertaForSequenceClassification') as mock_model:
                with patch('analyzer.codebert_analyzer.torch') as mock_torch:
                    # Mock tokenizer
                    mock_tokenizer.from_pretrained.return_value = MagicMock()
                    mock_tokenizer.from_pretrained.return_value.return_tensors = MagicMock()
                    mock_tokenizer.from_pretrained.return_value.truncation = MagicMock()
                    mock_tokenizer.from_pretrained.return_value.padding = MagicMock()
                    
                    # Mock model
                    mock_model.from_pretrained.return_value = MagicMock()
                    mock_model.from_pretrained.return_value.return_value.logits = MagicMock()
                    
                    # Mock torch
                    mock_torch.argmax.return_value.item.return_value = 2  # Security Risk
                    
                    analyzer = CodeBERTAnalyzer()
                    result = analyzer.analyze(test_code)
                    
                    assert result == "Security Risk"


if __name__ == "__main__":
    pytest.main([__file__])
