import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/hxros2/chapt3/topic_practice_ws/src/install/status_publisher'
