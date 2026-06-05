#
# from paddleocr import PaddleOCR
#
# ocr = PaddleOCR(
#     use_doc_orientation_classify=False, # 通过 use_doc_orientation_classify 参数指定不使用文档方向分类模型
#     use_doc_unwarping=False, # 通过 use_doc_unwarping 参数指定不使用文本图像矫正模型
#     use_textline_orientation=False, # 通过 use_textline_orientation 参数指定不使用文本行方向分类模型
# )
# # ocr = PaddleOCR(lang="en") # 通过 lang 参数来使用英文模型
# # ocr = PaddleOCR(ocr_version="PP-OCRv4") # 通过 ocr_version 参数来使用 PP-OCR 其他版本
# # ocr = PaddleOCR(device="gpu") # 通过 device 参数使得在模型推理时使用 GPU
# # ocr = PaddleOCR(
# #     text_detection_model_name="PP-OCRv5_server_det",
# #     text_recognition_model_name="PP-OCRv5_server_rec",
# #     use_doc_orientation_classify=False,
# #     use_doc_unwarping=False,
# #     use_textline_orientation=False,
# # ) # 更换 PP-OCRv5_server 模型
# result = ocr.predict("./general_ocr_002.png")
# for res in result:
#     res.print()
#     res.save_to_img("output")
#     res.save_to_json("output")
#
# from paddleocr import PaddleOCR
#
# ocr = PaddleOCR(
#     use_doc_orientation_classify=False, # 通过 use_doc_orientation_classify 参数指定不使用文档方向分类模型
#     use_doc_unwarping=False, # 通过 use_doc_unwarping 参数指定不使用文本图像矫正模型
#     use_textline_orientation=False, # 通过 use_textline_orientation 参数指定不使用文本行方向分类模型
# )
# # ocr = PaddleOCR(lang="en") # 通过 lang 参数来使用英文模型
# # ocr = PaddleOCR(ocr_version="PP-OCRv4") # 通过 ocr_version 参数来使用 PP-OCR 其他版本
# # ocr = PaddleOCR(device="gpu") # 通过 device 参数使得在模型推理时使用 GPU
# # ocr = PaddleOCR(
# #     text_detection_model_name="PP-OCRv5_server_det",
# #     text_recognition_model_name="PP-OCRv5_server_rec",
# #     use_doc_orientation_classify=False,
# #     use_doc_unwarping=False,
# #     use_textline_orientation=False,
# # ) # 更换 PP-OCRv5_server 模型
# result = ocr.predict("./general_ocr_002.png")
# for res in result:
#     res.print()
#     res.save_to_img("output")
#     res.save_to_json("output")
import subprocess
import os

# ================= 你的仓库配置 =================
REPO_URL = "https://github.com/xzdl666/ocr.git"


# ===============================================

def run_cmd(cmd):
    """通过 Python 调用系统终端的辅助函数"""
    try:
        # shell=True 允许我们执行系统命令，capture_output 用来捕获返回的文字
        result = subprocess.run(cmd, shell=True, check=True, text=True, capture_output=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"❌ 执行命令失败: {cmd}")
        print(f"错误信息:\n{e.stderr}")


def main():
    print("🚀 开始通过 Python 全自动推送纯代码...")

    # 1. 初始化本地 Git 仓库
    run_cmd("git init")

    # 2. 清理可能残留的旧连接，并重新绑定你的 GitHub
    run_cmd("git remote remove origin")
    run_cmd(f"git remote add origin {REPO_URL}")

    # 3. 抓取当前文件夹下的所有纯代码文件
    print("📦 正在打包代码文件...")
    run_cmd("git add .")

    # 4. 本地存盘提交
    run_cmd('git commit -m "从零开始，完美的纯代码推送"')

    # 5. 分支改名并推送到云端
    run_cmd("git branch -M main")
    print("🛰️ 正在全力冲向 GitHub，请稍候...")
    run_cmd("git push -u origin main")

    print("🎉 恭喜！Python 脚本运行完毕。请去你的 GitHub 网页端刷新看一眼！")


if __name__ == "__main__":
    main()