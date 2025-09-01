import git
import requests
import os
import subprocess
import shutil
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('GROK_API_KEY')
API_URL = 'https://api.x.ai/v1/chat/completions'

def find_conflicted_files(repo_path):
    repo = git.Repo(repo_path)
    conflicted_files = []
    for item in repo.index.unmerged_blobs():
        conflicted_files.append(item[0])
    return conflicted_files

def parse_conflict(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()
    yours = []
    theirs = []
    in_yours = False
    in_theirs = False
    for line in lines:
        if line.startswith('<<<<<<<'):
            in_yours = True
        elif line.startswith('======='):
            in_yours = False
            in_theirs = True
        elif line.startswith('>>>>>>>'):
            in_theirs = False
        elif in_yours:
            yours.append(line)
        elif in_theirs:
            theirs.append(line)
    return ''.join(yours), ''.join(theirs)

def ai_merge(yours, theirs, language='Python'):
    prompt = f"Merge these two conflicting code versions into one valid {language} code. Yours: {yours} Theirs: {theirs}. Output only the merged code."
    response = requests.post(API_URL, json={
        'model': 'grok-4',
        'messages': [{'role': 'user', 'content': prompt}],
        'api_key': API_KEY
    })
    if response.status_code == 200:
        return response.json()['choices'][0]['message']['content']
    else:
        raise Exception(f"AI API call failed: {response.text}")

def apply_merge(file_path, merged_code, original_content):
    backup_path = file_path + '.backup_old'
    with open(backup_path, 'w') as f:
        f.write(original_content)
    
    with open(file_path, 'r') as f:
        lines = f.readlines()
    new_lines = []
    skip = False
    for line in lines:
        if line.startswith('<<<<<<<'):
            skip = True
            new_lines.append(merged_code + '\n')
        elif line.startswith('>>>>>>>'):
            skip = False
        elif not skip:
            new_lines.append(line)
    with open(file_path, 'w') as f:
        f.writelines(new_lines)
    
    return backup_path

def run_tests(test_command='pytest'):
    result = subprocess.run(test_command, shell=True, capture_output=True)
    if result.returncode == 0:
        print("Tests passed!")
        return True, ""
    else:
        error = result.stderr.decode()
        print(f"Tests failed: {error}")
        return False, error

def store_new_version(file_path, merged_code):
    new_backup = file_path + '.backup_new'
    with open(new_backup, 'w') as f:
        f.write(merged_code)
    return new_backup

def main(repo_path='example_project', test_command='pytest', language='Python'):
    conflicted_files = find_conflicted_files(repo_path)
    for file in conflicted_files:
        with open(file, 'r') as f:
            original = f.read()
        yours, theirs = parse_conflict(file)
        merged = ai_merge(yours, theirs, language)
        old_backup = apply_merge(file, merged, original)
        success, error = run_tests(test_command)
        if not success:
            prompt_add = f"Previous merge failed tests: {error}. Fix it."
            merged = ai_merge(yours + prompt_add, theirs, language)
            apply_merge(file, merged, original)
            success, error = run_tests(test_command)
        new_backup = store_new_version(file, merged)
        print(f"Resolved {file}. Backups: {old_backup}, {new_backup}")

if __name__ == '__main__':
    main()