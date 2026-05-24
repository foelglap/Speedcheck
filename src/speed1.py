# Python program to test 
# internet speed 



# https://github.com/sivel/speedtest-cli
import speedtest  # type: ignore[import-untyped]
import time
import pandas as pd
import datetime

interv = 30
try:
    st = speedtest.Speedtest()

except:
    print("no Internet Connection")
    exit()

def get_speed():



    now = datetime.datetime.now()

    down = st.download()

    #if down == 0:
    #    print ("nownt")
    #    time.sleep(20)
        
    download_mbs = round(down / (10**6), 2)        
    downstr=str(download_mbs)
    
    return (now.strftime("%Y-%m-%d-%H:%M:%S "), downstr)

    

def update_csv(internet_speeds):
    # Get today's date in the form Month/Day/Year
    date_today = internet_speeds[0]
   
    # File with the dataset
    csv_file_name = "internet_speeds_dataset.csv"

    # Load the CSV to update
    try:
        csv_dataset = pd.read_csv(csv_file_name, index_col="Date")
    # If there's an error, assume the file does not exist and create\
    # the dataset from scratch
    except:
        csv_dataset = pd.DataFrame(
            list(),
            columns=["Download (Mb/s)"]
        )

    # Create a one-row DataFrame for the new test results
    results_df = pd.DataFrame(
        [[ internet_speeds[1] ]],
        columns=["Download (Mb/s)"],
        index=[date_today]
    )

    updated_df = pd.concat([csv_dataset, results_df], sort=False)
    # https://stackoverflow.com/a/34297689/9263761
    updated_df\
        .loc[~updated_df.index.duplicated(keep="last")]\
        .to_csv(csv_file_name, index_label="Date")

   
    
while True: 

    speedStr= get_speed()   
    print (speedStr)
    update_csv(speedStr)
    time.sleep(interv)
    