import matplotlib.pyplot as plt
from wordcloud import WordCloud
import numpy as np
from .database import get_descriptions_by_sentiment_range
from .config import load_config
import os
import matplotlib.font_manager as fm


def setup_chinese_font():
    """
    Setup a Chinese font for matplotlib using the configured font directory
    """
    # Load the configuration to get the font directory
    config = load_config()
    font_dir = config['FONT_DIR']
    
    # Check if font directory exists
    if not os.path.isdir(font_dir):
        print(f"Font directory does not exist: {font_dir}")
        print("Please create the directory and add Chinese font files to it")
        return True  # Continue with default font
    
    # Get all font files in the directory (with common font extensions)
    font_extensions = ['.ttf', '.TTF', '.otf', '.OTF', '.ttc', '.TTC']
    font_files = [f for f in os.listdir(font_dir) 
                  if any(f.lower().endswith(ext.lower()) for ext in font_extensions)]
    
    if font_files:
        # Use the first font file found
        font_name = font_files[0]
        font_path = os.path.join(font_dir, font_name)
        
        try:
            # Register the font with matplotlib
            fm.fontManager.addfont(font_path)
            
            # Get the font name without extension for configuration
            font_name_key = os.path.splitext(font_name)[0]
            
            # Apply the font configuration
            plt.rcParams['font.sans-serif'] = [font_name_key]
            plt.rcParams['axes.unicode_minus'] = False  # Handle minus signs properly
            print(f"Using configured font: {font_name} from {font_dir}")
            return True
        except Exception as e:
            print(f"Could not load font {font_path}: {e}")
    
    # If no font found in the configured directory, inform the user
    print(f"No font files found in configured directory: {font_dir}")
    print(f"Please place a Chinese font file (e.g., .ttf, .otf, .ttc) in the {font_dir} directory")
    print("Continuing with default font (Chinese text may not display properly)")
    
    # Return True to indicate we can continue (even without Chinese font)
    return True


def get_chinese_font_path():
    """
    Get the path to any font from the configured font directory
    """
    # Load the configuration to get the font directory
    config = load_config()
    font_dir = config['FONT_DIR']
    
    # Check if font directory exists
    if not os.path.isdir(font_dir):
        return None
    
    # Get all font files in the directory (with common font extensions)
    font_extensions = ['.ttf', '.TTF', '.otf', '.OTF', '.ttc', '.TTC']
    font_files = [f for f in os.listdir(font_dir) 
                  if any(f.lower().endswith(ext.lower()) for ext in font_extensions)]
    
    if font_files:
        # Return the path to the first font file found
        font_name = font_files[0]
        return os.path.join(font_dir, font_name)
    
    # If no font found in the configured directory, return None
    return None


def create_wordcloud(texts, output_path, title):
    """
    Create a word cloud from a list of texts
    """
    if not texts or not any(text.strip() for text in texts):
        print(f"No texts provided for {title} word cloud")
        
        # Create an empty word cloud with a message indicating no data
        plt.figure(figsize=(10, 5))
        plt.text(0.5, 0.5, f'No data for {title}', 
                 horizontalalignment='center', 
                 verticalalignment='center',
                 transform=plt.gca().transAxes,
                 fontsize=20)
        plt.title(title)
        plt.axis('off')
        
        # Save the empty word cloud
        plt.savefig(output_path)
        plt.close()
        
        print(f"Empty word cloud with message saved to {output_path}")
        return
    
    # Combine all texts into a single string
    combined_text = ' '.join(texts)
    
    if not combined_text.strip():
        print(f"No content in texts for {title} word cloud")
        
        # Create an empty word cloud with a message indicating no data
        plt.figure(figsize=(10, 5))
        plt.text(0.5, 0.5, f'No content for {title}', 
                 horizontalalignment='center', 
                 verticalalignment='center',
                 transform=plt.gca().transAxes,
                 fontsize=20)
        plt.title(title)
        plt.axis('off')
        
        # Save the empty word cloud
        plt.savefig(output_path)
        plt.close()
        
        print(f"Empty word cloud with message saved to {output_path}")
        return
    
    # Get Chinese font path from the configured directory
    font_path = get_chinese_font_path()
    
    if font_path:
        print(f"Using font for word cloud: {font_path}")
    else:
        print("No Chinese font found in configured directory, using default font")
    
    # Create word cloud with the font if available
    wordcloud = WordCloud(
        width=800, 
        height=400, 
        background_color='white',
        max_words=100,
        font_path=font_path,  # Use the Chinese font if available
        colormap='viridis'
    ).generate(combined_text)
    
    # Create plot
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.title(title)
    plt.axis('off')
    plt.tight_layout()
    
    # Save the word cloud
    plt.savefig(output_path)
    plt.close()
    
    print(f"Word cloud saved to {output_path}")





def create_pie_chart(db_path, output_path):
    """
    Create a pie chart showing the distribution of sentiments
    """
    # Set up Chinese font for the plot
    setup_chinese_font()
    
    # Get descriptions in each sentiment range
    neg_descs = get_descriptions_by_sentiment_range(db_path, 0.0, 0.34)  # 0.0 - 0.34: Negative
    neu_descs = get_descriptions_by_sentiment_range(db_path, 0.34, 0.65)  # 0.34 - 0.65: Neutral
    pos_descs = get_descriptions_by_sentiment_range(db_path, 0.65, 1.0)  # 0.65 - 1.0: Positive
    
    # Count the number of descriptions in each range
    counts = [len(neg_descs), len(neu_descs), len(pos_descs)]
    labels = ['Negative (0.0-0.34)', 'Neutral (0.34-0.65)', 'Positive (0.65-1.0)']
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    
    # Include all ranges even if count is 0
    # This ensures all sentiment categories appear in the pie chart
    non_zero_counts = [count for count in counts if count > 0]
    
    if not non_zero_counts:
        print("No sentiment data available for pie chart")
        return
    
    # Create pie chart with all categories
    plt.figure(figsize=(8, 8))
    # Only show percentage for non-zero values, hide for zero values
    autopct_func = lambda pct: f'{pct:.1f}%' if pct > 0 else ''
    plt.pie(
        counts, 
        labels=labels, 
        colors=colors,
        autopct=autopct_func,
        startangle=90,
        explode=(0.05, 0.05, 0.05)  # Slightly separate the segments
    )
    plt.title('Sentiment Distribution', fontsize=16)
    plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
    
    # Save the pie chart
    plt.savefig(output_path, bbox_inches='tight')
    plt.close()
    
    print(f"Pie chart saved to {output_path}")


def generate_visualizations(db_path, output_dir):
    """
    Generate all visualizations: word clouds for each sentiment range and a pie chart
    """
    # Setup Chinese font for matplotlib
    setup_chinese_font()
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Get descriptions by sentiment range
    neg_descs = get_descriptions_by_sentiment_range(db_path, 0.0, 0.34)
    neu_descs = get_descriptions_by_sentiment_range(db_path, 0.34, 0.65)
    pos_descs = get_descriptions_by_sentiment_range(db_path, 0.65, 1.0)
    
    # Create word clouds for each sentiment range
    create_wordcloud(
        neg_descs,
        os.path.join(output_dir, 'negative_wordcloud.png'),
        'Negative Sentiment Word Cloud (0.0-0.34)'
    )
    
    create_wordcloud(
        neu_descs,
        os.path.join(output_dir, 'neutral_wordcloud.png'),
        'Neutral Sentiment Word Cloud (0.34-0.65)'
    )
    
    create_wordcloud(
        pos_descs,
        os.path.join(output_dir, 'positive_wordcloud.png'),
        'Positive Sentiment Word Cloud (0.65-1.0)'
    )
    
    # Create overall pie chart
    create_pie_chart(
        db_path,
        os.path.join(output_dir, 'sentiment_distribution.png')
    )