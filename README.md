<p align="center">
  <a href="https://play.google.com/store/apps/dev?id=7086930298279250852" target="_blank">
    <img alt="" src="https://github-production-user-asset-6210df.s3.amazonaws.com/125717930/246971879-8ce757c3-90dc-438d-807f-3f3d29ddc064.png" width=500/>
  </a>  
</p>

### Our facial recognition algorithm is globally top-ranked by NIST in the FRVT 1:1 leaderboards. <span><img src="https://github.com/kby-ai/.github/assets/125717930/bcf351c5-8b7a-496e-a8f9-c236eb8ad59e" alt="badge" width="36" height="20"></span>  
[Latest NIST FRVT evaluation report 2024-12-20](https://pages.nist.gov/frvt/html/frvt11.html)  

![FRVT Sheet](https://github.com/user-attachments/assets/16b4cee2-3a91-453f-94e0-9e81262393d7)

#### 🆔 ID Document Liveness Detection - Linux - [Here](https://web.kby-ai.com)  <span><img src="https://github.com/kby-ai/.github/assets/125717930/bcf351c5-8b7a-496e-a8f9-c236eb8ad59e" alt="badge" width="36" height="20"></span>
#### 🤗 Hugging Face - [Here](https://huggingface.co/kby-ai)
#### 📚 Product & Resources - [Here](https://github.com/kby-ai/Product)
#### 🛟 Help Center - [Here](https://docs.kby-ai.com)
#### 💼 KYC Verification Demo - [Here](https://github.com/kby-ai/KYC-Verification-Demo-Android)
#### 🙋‍♀️ Docker Hub - [Here](https://hub.docker.com/r/kbyai/palmprint-recognition)
```bash
sudo docker pull kbyai/palmprint-recognition:latest
sudo docker run -v ./license.txt:/home/ubuntu/kby-ai-palmprint/license.txt -p 8084:8080 -p 9004:9000 kbyai/palmprint-recognition:latest
```

# Palmprint Recognition-Docker
## Overview
This repository demonstrates an efficient and accurate palmprint recognition technology by implementing palm-print comparison based on palmprint feature extraction and face matching algorithm, which was implemented via a `Dockerized Flask API`.<br/>
It includes features that allow for testing plamprint recognition between two images using both image files and `base64-encoded` images.

> In this repo, we integrated `KBY-AI`'s palmprint recognition solution into `Linux Server SDK` by wrapping with docker image.<br/>
> We can customize the SDK to align with customer's specific requirements.

### ◾PalmRecognitionSDK Product List
  | No.      | Repository | SDK Details | Status |
  |------------------|------------------|------------------|------------------|
  | ➡️        | <b>[Palmprint Recognition - Linux](https://github.com/kby-ai/Palmprint-Recognition-Linux)</b>    | <b>Palmprint Comparison Linux SDK</b> | <b>Available</b> |
  | 2        | [Palmprint Recognition - Docker](https://hub.docker.com/r/kbyai/palmprint-recognition)    | Palmprint Comparison Docker Image | Available |
  | 3        | [Palmvein Recognition - Linux](https://github.com/kby-ai/Palmvein-Recognition-Docker)    | Palmvein Comparison Linux SDK | Available |
  | 4        | [Palmprint Recognition - Android](https://github.com/kby-ai/Palmprint-Recognition-Android)    | Palmprint Comparison Android SDK | Available |
  | 5        | [Palmprint Recognition - iOS](https://github.com/kby-ai/Palmprint-Recognition-iOS)    | Palmprint Comparison iOS SDK | Available |
  | 6        | [Palmvein Recognition - Docker](https://hub.docker.com/r/kbyai/palmvein-recognition)    | Palmvein Comparison Docker Image | Available |

> To get more products, please visit products [here](https://github.com/kby-ai):<br/>

## Try the API
### Online Demo
  This `SDK` can be tested on online test demo page [here](https://web.kby-ai.com):
  > Please select tab 'Palmprint Recognition` for this SDK
  ![image](https://github.com/user-attachments/assets/717aff3f-0e3e-4111-9976-186d84362713)
  
### Postman
  The `API` can be evaluated through `Postman` tool. Here are the endpoints for testing:
  - Test with an image file: Send a `POST` request to `http://89.116.159.229:8084/compare_palm`.
  - Test with a `base64-encoded` image: Send a `POST` request to `http://89.116.159.229:8084/compare_palm_base64`.
    ![image](https://github.com/user-attachments/assets/14db34cd-ee24-4c04-a0fe-6f06a254067b)

## SDK License

This project demonstrates `KBY-AI`'s `Palmprint Recognition Server SDK`, which requires a license per machine.

- The code below shows how to use the license: https://github.com/kby-ai/Palmprint-Recognition-Docker/blob/08fd964ef12e01754e16d1fbdd061e1ad24ea26a/app.py#L40-L45

- To request the license, please provide us with the `machine code` obtained from the `getMachineCode` function.

#### Please contact us:</br>
🧙`Email:` contact@kby-ai.com</br>
🧙`Telegram:` [@kbyaisupport](https://t.me/kbyaisupport)</br>
🧙`WhatsApp:` [+1 (334) 840-2323](https://wa.me/+13348402323)</br>
🧙`Discord:` [KBY-AI Community](https://discord.gg/dRQgmnEDR)</br>
  
## How to run

### 1. System Requirements
  - `CPU`: 2 cores or more (Recommended: 2 cores)
  - `RAM`: 4 GB or more (Recommended: 8 GB)
  - `HDD`: 4 GB or more (Recommended: 8 GB)
  - `OS`: `Ubuntu 20.04` or later

### 2. Setup and Test
  - Clone the project:
    ```bash
    git clone https://github.com/kby-ai/Palmprint-Recognition-Docker.git
    ```
    ```bash
    cd Palmprint-Recognition-Docker
    ```
  - Build the `Docker` image:
    ```bash
    sudo docker build --pull --rm -f Dockerfile -t kby-ai-palmprint:latest .
    ```
  - Run the `Docker` container:
    ```bash
    sudo docker run -v ./license.txt:/home/ubuntu/kby-ai-palmprint/license.txt -p 8084:8080 -p 9004:9000 kby-ai-palmprint
    ```
  - Send us the `machine code` and then we will give you a license key to make the `SDK` activate.
  
    After that, update the `license.txt` file by overwriting the `license key` that you received. Then, run the `Docker` container again.</br>
    It must then print:
    
    ```
    activation: 0
    init: 0
    ```
    
    | Code | Meaning |
    |---|---|
    | 0 | Success |
    | -1 | Invalid license, or online activation failed |
    | -3 | License expired |
    | -4 | Not activated |
    | -5 | Models could not be loaded |

    ![image](https://github.com/user-attachments/assets/08865793-ee4e-4ede-aaf1-8fa70a8d8faa)
    
    ![image](https://github.com/user-attachments/assets/194b8666-8638-4ffc-8ee3-63f2ba491763)

  - Here are the endpoints to test the `API` through `Postman`:

    Test with an image file: Send a `POST` request to `http://{xx.xx.xx.xx}:8084/compare_palm`.
    
    Test with a `base64-encoded` image: Send a `POST` request to `http://{xx.xx.xx.xx}:8084/compare_palm_base64`.

### 3. Execute the Gradio demo
  - Run the demo with the following command:
    ```bash
    cd gradio
    pip install -r requirements.txt
    python demo.py
    ```
  - `SDK` can be tested on the following URL: `http://127.0.0.1:9004`

## About SDK
### 1. APIs
  | Endpoint | Request |
  |---|---|
  | `POST /compare_palm` | Form files `file1` and `file2` |
  | `POST /compare_palm_base64` | JSON with `base64_1` and `base64_2` |
  
  ```bash
  curl -F file1=@gradio/palm_examples/palm1_l1.jpg -F file2=@gradio/palm_examples/palm1_l2.jpg \
      http://127.0.0.1:8084/compare_palm
  ```
  
  ```json
  {"match":true,"resultCode":"Ok","similarity":0.8491,"threshold":0.65}
  ```
  
  If the comparison is not possible, `resultCode` gives the reason: `No palm1`,
  `No palm2`, `Failed to open file1`, `Failed to open file2` or `SDK is not activated`.
### 2. Sample Results
Similarity of the photos in `gradio/palm_examples`, measured with the `Docker` container on `2026-12-28`. A score above `0.65` is a match (bold).

| Palm 1 | `palm1_l2.jpg` | `palm2_r2.jpg` | `palm3_r2.jpg` |
|---|---|---|---|
| `palm1_l1.jpg` | **0.849** | 0.016 | 0.013 |
| `palm2_r1.jpg` | 0.068 | **0.868** | 0.046 |
| `palm3_r1.jpg` | 0.013 | 0.020 | **0.724** |

All `9` results are correct: photos with the same palm number show the same palm.
This is a small reference check, not a measure of overall accuracy.
