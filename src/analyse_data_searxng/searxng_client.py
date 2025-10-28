from searxng_wrapper import SearxngWrapper
import json


def fetch_searxng_data(host, port, query, time_interval=None, limits=300):
    """
    Fetch data from SearXNG server using searxng-wrapper
    :param host: SearXNG server host
    :param port: SearXNG server port
    :param query: Search query
    :param time_interval: Time interval for search (optional, default: month)
    :param limits: Maximum number of results to fetch (default: 300)
    :return: Search results from SearXNG
    """
    # Construct the base URL for the SearXNG instance
    base_url = f"http://{host}:{port}"
    
    # Create a SearxNG client instance
    searxng = SearxngWrapper(base_url)
    
    try:
        # Prepare search parameters
        search_kwargs = {
            'q': query,  # Query string
        }
        
        # Add time interval if provided
        if time_interval:
            # searxng-wrapper expects values like 'day', 'week', 'month', 'year'
            valid_intervals = ['day', 'week', 'month', 'year']
            if time_interval.lower() in valid_intervals:
                search_kwargs['time_range'] = time_interval.lower()
            else:
                # Default to 'month' if an invalid interval is provided
                search_kwargs['time_range'] = 'month'
        else:
            # Default to 'month' if no time_interval is specified
            search_kwargs['time_range'] = 'month'
        
        # Note: searxng-wrapper does not have a direct limit parameter,
        # but we can make multiple queries if needed or the underlying API might have its own limits
        
        # Perform the search
        response = searxng.search(**search_kwargs)
        
        # If the response has more than the specified limit, truncate it
        if hasattr(response, 'results') and len(response.results) > limits:
            response.results = response.results[:limits]
        
        return response
    except Exception as e:
        print(f"Error fetching data from SearXNG: {e}")
        return None