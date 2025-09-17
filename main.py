from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
import pandas as pd

search_year = 2010
url = f"https://www.scrapethissite.com/pages/ajax-javascript/#{search_year}"


# Initialize Chrome driver with options
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

driver.get(url)
sleep(3)

movie_titles = driver.find_elements(By.CLASS_NAME, "film-title")
movie_nominations = driver.find_elements(By.CLASS_NAME, "film-nominations")
movie_awards = driver.find_elements(By.CLASS_NAME, "film-awards")
movie_best_pictures = driver.find_elements(By.CLASS_NAME, "film-best-picture")
movie_best_picture = []

for best_picture in movie_best_pictures:
    try:
        best_picture.find_element(
            By.TAG_NAME, "i")
        movie_best_picture.append("Best Picture")
    except:
        movie_best_picture.append("")


def get_movies():
    movies_list = [
        {
            "title": movie_titles[i].text,
            "nominations": movie_nominations[i].text,
            "awards": movie_awards[i].text,
            "best_picture": movie_best_picture[i]
        }
        for i, m in enumerate(movie_titles)
    ]

    return movies_list


pd_movie = pd.DataFrame(get_movies())
movies = get_movies()
driver.get("https://forms.gle/LQX6RCH7cdQC4ueb7")
sleep(2)

for i, movie in enumerate(movies):
    q_title = driver.find_element(
        By.XPATH,
        '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    q_nominations = driver.find_element(
        By.XPATH,
        '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'
                                        )
    q_awards = driver.find_element(
        By.XPATH,
        '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'
                                   )
    q_best_picture = driver.find_element(
        By.XPATH,
        '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div[1]/div/div[1]/input'
                                         )
    q_year = driver.find_element(
        By.XPATH,
        '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[5]/div/div/div[2]/div/div[1]/div/div[1]/input'
                                 )
    submit_button = driver.find_element(By.CSS_SELECTOR, 'div[role="button"]')

    q_title.send_keys(movie["title"])
    sleep(0.2)
    q_nominations.send_keys(movie["nominations"])
    sleep(0.2)
    q_awards.send_keys(movie["awards"])
    sleep(0.2)
    q_best_picture.send_keys(movie["best_picture"])
    sleep(0.2)
    q_year.send_keys(str(search_year))
    sleep(0.2)
    submit_button.click()
    sleep(0.2)
    driver.get("https://forms.gle/LQX6RCH7cdQC4ueb7")
driver.quit()
