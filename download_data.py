import kagglehub

path = kagglehub.dataset_download(
    "vivek468/superstore-dataset-final",
    output_dir="./data"
)

print("Dataset baixado em:", path)
