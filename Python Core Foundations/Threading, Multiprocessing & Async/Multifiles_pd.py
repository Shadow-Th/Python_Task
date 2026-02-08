from threading import Thread
import pathlib, requests
script_dir = pathlib.Path(__file__).parent.resolve()
folder_path = script_dir / "parallel_downloads"
folder_path.mkdir(exist_ok=True)

def download_files(img_url, save_path):
    try:
        headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36"
    }
        print(f"Starting download: {save_path.name}")
        response = requests.get(img_url, headers=headers, timeout=10)
        response.raise_for_status() 
        
        with open(save_path, 'wb') as file:
            file.write(response.content)
        print(f"Finished: {save_path.name}")
    except Exception as e:
        print(f"Error downloading {save_path.name}: {e}")
downloads = [
    ("https://commons.wikimedia.org/wiki/File:Flower_stock_photo.jpg", folder_path / "pic_1.jpg"),
    ("https://commons.wikimedia.org/wiki/File:Tiger_in_the_water.jpg", folder_path / "pic_2.jpg"),
    ("https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf", folder_path / "pdf3.pdf")
]

threads = []
for url, path in downloads:
    t = Thread(target=download_files, args=(url, path))
    threads.append(t)
    t.start()  

for t in threads:
    t.join()