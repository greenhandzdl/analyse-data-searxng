import os
import sys
import json
# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from .config import load_config
from .searxng_client import fetch_searxng_data
from .database import create_database, insert_descriptions, update_sentiment, get_descriptions_with_sentiment
from .sentiment_analysis import initialize_sentiment_analyzer, batch_analyze_sentiment
from .visualization import generate_visualizations


def main():
    print("Starting data analysis pipeline...")
    
    # Load configuration
    config = load_config()
    print(f"Configuration loaded: {config}")
    
    # Create output directories if they don't exist
    os.makedirs(config['OUTPUT_DATA'], exist_ok=True)
    os.makedirs(config['OUTPUT_DB'], exist_ok=True)
    os.makedirs(config['OUTPUT_PIC'], exist_ok=True)
    
    # Define database path
    db_path = os.path.join(config['OUTPUT_DB'], 'descriptions.db')
    
    # Create database and table
    create_database(db_path)
    print(f"Database created at {db_path}")
    
    # Fetch data from SearXNG
    print(f"Fetching data from SearXNG server at {config['SEARXNG_HOST']}:{config['SEARXNG_PORT']}")
    print(f"Searching for: '{config['KEY_WORDS']}' with time interval: {config['TIME_INTERVAL']} and limits: {config['LIMITS']}")
    
    search_results = fetch_searxng_data(
        host=config['SEARXNG_HOST'],
        port=config['SEARXNG_PORT'],
        query=config['KEY_WORDS'],
        time_interval=config['TIME_INTERVAL'],
        limits=config['LIMITS']
    )
    
    if search_results is None:
        print("Failed to fetch data from SearXNG")
        return
    
    # Extract descriptions from search results
    descriptions = []
    if hasattr(search_results, 'results'):  # Check if search_results has a 'results' attribute
        for result in search_results.results:
            # Try to extract content or description from the result
            if hasattr(result, 'content') and result.content:
                descriptions.append(result.content)
            elif hasattr(result, 'description') and result.description:
                descriptions.append(result.description)
            elif hasattr(result, 'title') and result.title:
                # If content and description are not available, use the title
                descriptions.append(result.title)
    
    print(f"Found {len(descriptions)} descriptions")
    
    # Save raw data to JSON
    json_path = os.path.join(config['OUTPUT_DATA'], 'search_results.json')
    
    # Convert the search_results to a serializable format
    if hasattr(search_results, 'results'):
        serializable_results = {
            'number_of_results': len(search_results.results),
            'results': []
        }
        for result in search_results.results:
            result_dict = {}
            for attr in dir(result):
                if not attr.startswith('_'):  # Skip private attributes
                    attr_value = getattr(result, attr)
                    if not callable(attr_value) and isinstance(attr_value, (str, int, float, bool, type(None))):
                        result_dict[attr] = attr_value
            serializable_results['results'].append(result_dict)
    else:
        serializable_results = {}
    
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(serializable_results, f, ensure_ascii=False, indent=2)
    print(f"Raw search results saved to {json_path}")
    
    # Clear any existing descriptions in the database to avoid duplicates
    import sqlite3
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM descriptions')
    conn.commit()
    conn.close()
    print("Cleared existing descriptions from database")
    
    # Insert descriptions into database
    if descriptions:
        insert_descriptions(db_path, descriptions)
        print(f"Inserted {len(descriptions)} descriptions into database")
    
        # Initialize sentiment analyzer
        print("Initializing sentiment analyzer...")
        analyzer = initialize_sentiment_analyzer()
        
        # Perform sentiment analysis
        print("Performing sentiment analysis...")
        # Get all descriptions from the database again after insertions
        all_descriptions = get_descriptions_with_sentiment(db_path)
        
        for idx, (desc_id, desc, _) in enumerate(all_descriptions):
            if desc.strip():  # Only analyze non-empty descriptions
                # Use the correct approach for the sentiment analyzer
                result = analyzer(desc)[0]
                label = result['label']
                score = result['score']
                
                # Convert model output to 0-1 scale
                # For models with labels like 'POSITIVE'/'NEGATIVE'
                if 'POS' in label.upper() or 'positive' in label.lower() or 'POSITIVE' == label:
                    # Convert confidence score to 0.5-1.0 range for positive
                    sentiment = 0.5 + (score / 2.0)
                elif 'NEG' in label.upper() or 'negative' in label.lower() or 'NEGATIVE' == label:
                    # Convert confidence score to 0.0-0.5 range for negative
                    sentiment = 0.5 - (score / 2.0)
                else:
                    # For neutral or other labels, return neutral value
                    sentiment = 0.5

                # Ensure value is within 0-1 range
                sentiment = max(0.0, min(1.0, sentiment))
                
                update_sentiment(db_path, desc_id, sentiment)
                print(f"Processed {idx+1}/{len(all_descriptions)}: Sentiment = {sentiment:.3f}")
            else:
                # Set neutral sentiment for empty descriptions
                update_sentiment(db_path, desc_id, 0.5)
        
        # Generate visualizations
        print("Generating visualizations...")
        generate_visualizations(db_path, config['OUTPUT_PIC'])
        
        print("Analysis complete!")
        print(f"Results saved to:")
        print(f"  - JSON data: {json_path}")
        print(f"  - Database: {db_path}")
        print(f"  - Visualizations: {config['OUTPUT_PIC']}/")
    else:
        print("No descriptions found in search results")


if __name__ == "__main__":
    main()