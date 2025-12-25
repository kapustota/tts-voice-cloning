#!/usr/bin/env python3
"""
Voice Cloning TTS - простой скрипт для клонирования голоса
Использование: python voice_clone.py <voice_file.wav> "<text>"
"""

import os
import sys
import warnings

# Подавляем предупреждения о deprecated функциях
warnings.filterwarnings("ignore", category=FutureWarning)

from TTS.api import TTS
import torch

def main():
    if len(sys.argv) != 3:
        print("Использование: python voice_clone.py <voice_file> \"<text>\"")
        print("Пример: python voice_clone.py voice.wav \"Hello, this is a test\"")
        sys.exit(1)
    
    voice_file = sys.argv[1]
    text = sys.argv[2]
    
    # Определяем рабочую директорию (в Docker это /app/data)
    if os.path.exists("/app/data"):
        work_dir = "/app/data"
        output_file = "/app/data/output.wav"
    else:
        work_dir = "."
        output_file = os.path.abspath("output.wav")
    
    print(f"Output will be saved to: {output_file}")
    
    # Проверяем наличие файла
    if not os.path.exists(voice_file):
        print(f"❌ Файл {voice_file} не найден!")
        sys.exit(1)
    
    print("Инициализация TTS модели...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Используется устройство: {device}")
    
    # Инициализируем TTS
    tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", 
              progress_bar=True).to(device)
    
    print(f"\nКлонирование голоса из: {voice_file}")
    print(f"Текст: {text}\n")
    
    # TTS библиотека сохраняет в рабочую директорию контейнера (/app)
    # Поэтому сохраняем во временный файл, затем перемещаем в нужное место
    temp_output = "output.wav"
    
    # Генерируем речь
    tts.tts_to_file(
        text=text,
        speaker_wav=voice_file,
        language="en",
        file_path=temp_output
    )
    
    # Перемещаем файл в нужное место, если мы в Docker
    import shutil
    temp_output_abs = os.path.abspath(temp_output)  # /app/output.wav
    
    print(f"\n[DEBUG] Checking conditions:")
    print(f"  /app/data exists: {os.path.exists('/app/data')}")
    print(f"  {temp_output_abs} exists: {os.path.exists(temp_output_abs)}")
    
    if os.path.exists("/app/data") and os.path.exists(temp_output_abs):
        final_output = "/app/data/output.wav"
        try:
            shutil.move(temp_output_abs, final_output)
            print(f"\n✅ Готово! Результат сохранен в: {final_output}")
        except Exception as e:
            print(f"\n⚠️ Ошибка при перемещении файла: {e}")
            print(f"Файл остался в: {temp_output_abs}")
    else:
        print(f"\n✅ Готово! Результат сохранен в: {temp_output_abs}")
        if not os.path.exists("/app/data"):
            print(f"  (Примечание: /app/data не найден, файл остался в рабочей директории)")
        if not os.path.exists(temp_output_abs):
            print(f"  (Примечание: {temp_output_abs} не найден)")

if __name__ == "__main__":
    main()
