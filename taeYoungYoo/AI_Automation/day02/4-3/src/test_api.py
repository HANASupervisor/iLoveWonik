"""외부 GET API의 연결 상태 확인."""
import requests

def main():
    for post_id in (1, 2, 3):
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        data = response.json()
        print(f"ID={post_id} | response_id={data.get('id')} | title={data.get('title')}")

if __name__ == "__main__":
    main()
