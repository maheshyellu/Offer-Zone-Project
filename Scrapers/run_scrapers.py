from amazon_tv_scraper import run_amazon
from flipkart_tv_scraper import run_flipkart
from croma_tv_scraper import run_croma

def run_all_scrapers():
    print( "\nStarting ETL Pipeline" )

    print( "Running Amazon scraper..." )
    run_amazon()

    print( "Running Flipkart scraper..." )
    run_flipkart()

    print( "Running Croma scraper..." )
    run_croma()

    print( "\nETL Pipeline Finished" )

if __name__ == "__main__":
    run_all_scrapers()