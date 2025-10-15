import os
import logging
from flask import Flask, render_template, jsonify, request
from firecrawl import Firecrawl
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

FIRECRAWL_API_KEY = os.getenv('FIRECRAWL_API_KEY')
AUTH_TOKEN = os.getenv('AUTH_TOKEN')
DECKAI_SESSION_COOKIE = os.getenv('DECKAI_SESSION_COOKIE')
EMAIL = os.getenv('EMAIL')
PASSWORD = os.getenv('PASSWORD')
DEBUG_MODE = os.getenv('DEBUG', 'False').lower() == 'true'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scrape', methods=['POST'])
def scrape():
    try:
        if not FIRECRAWL_API_KEY:
            logger.error("FIRECRAWL_API_KEY not configured")
            return jsonify({
                'success': False,
                'error': 'Firecrawl API key not configured. Please add FIRECRAWL_API_KEY to your secrets.'
            }), 500
        
        url = 'https://deckai.app/battle-log'
        logger.info(f"Starting scrape for URL: {url}")
        
        firecrawl = Firecrawl(api_key=FIRECRAWL_API_KEY)
        
        headers = {}
        cookies = []
        
        if AUTH_TOKEN:
            headers['Authorization'] = f'Bearer {AUTH_TOKEN}'
            logger.info("Using AUTH_TOKEN for authentication")
        
        if DECKAI_SESSION_COOKIE:
            cookies.append(f'__Secure-next-auth.session-token={DECKAI_SESSION_COOKIE}')
            logger.info("Using session token for authentication")
        
        if EMAIL and PASSWORD:
            logger.info(f"Email and password provided: {EMAIL[:3]}***")
        
        if cookies:
            headers['Cookie'] = '; '.join(cookies)
        
        if headers:
            scrape_result = firecrawl.scrape(
                url,
                formats=['markdown', 'html'],
                headers=headers
            )
        else:
            scrape_result = firecrawl.scrape(
                url,
                formats=['markdown', 'html']
            )
        
        metadata_dict = None
        if hasattr(scrape_result, 'metadata') and scrape_result.metadata:
            if hasattr(scrape_result.metadata, 'model_dump'):
                metadata_dict = scrape_result.metadata.model_dump()
            elif hasattr(scrape_result.metadata, 'dict'):
                metadata_dict = scrape_result.metadata.dict()
            else:
                metadata_dict = dict(scrape_result.metadata)
        
        result_data = {
            'markdown': scrape_result.markdown if hasattr(scrape_result, 'markdown') else None,
            'html': scrape_result.html if hasattr(scrape_result, 'html') else None,
            'metadata': metadata_dict
        }
        
        logger.info("Scraping completed successfully")
        
        return jsonify({
            'success': True,
            'data': result_data
        })
        
    except ConnectionError as e:
        logger.error(f"Network error during scraping: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Network connection error. Please check your internet connection and try again.'
        }), 503
        
    except ValueError as e:
        logger.error(f"Invalid configuration or response: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Invalid configuration or API response. Please check your settings.'
        }), 400
        
    except Exception as e:
        logger.error(f"Unexpected error during scraping: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'An unexpected error occurred: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=DEBUG_MODE)
