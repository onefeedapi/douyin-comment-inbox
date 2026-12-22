from setuptools import setup
setup(name='douyin-comment-inbox',version='1.0.0',packages=['douyin_comment_inbox'],python_requires='>=3.9',
      package_data={'douyin_comment_inbox':['*.json','*.csv']},
      entry_points={'console_scripts':['douyin-comment-inbox=douyin_comment_inbox.runner:cli']})
