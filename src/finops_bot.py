import os
import logging
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=os.getenv('LOG_LEVEL', 'INFO'))
logger = logging.getLogger(__name__)

class FinOpsBot:
    def __init__(self):
        self.slack_token = os.getenv('SLACK_BOT_TOKEN')
        self.notion_key = os.getenv('NOTION_API_KEY')
        self.linear_key = os.getenv('LINEAR_API_KEY')
        logger.info("FinOps Bot initialized")
    
    def get_status(self):
        return {'status': 'operational'}

if __name__ == '__main__':
    bot = FinOpsBot()
    print("Bot running...")
