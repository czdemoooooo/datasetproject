import flask
from flask import request
from flask_cors import CORS
from api.test_api import test_api

from api.user_api import user_api
from api.task_api import task_api
from api.annotation_api import annotation_api
from api.data_package_api import data_package_api
from api.wallet_api import wallet_api
#  创建蓝图对象
app = flask.Flask(__name__)
CORS(app, supports_credentials=True)

app.register_blueprint(test_api, url_prefix='/test_api')

app.register_blueprint(user_api, url_prefix='/user_api')
app.register_blueprint(task_api, url_prefix='/task_api')
app.register_blueprint(annotation_api, url_prefix='/annotation_api')
app.register_blueprint(data_package_api, url_prefix='/data_package_api')
app.register_blueprint(wallet_api, url_prefix='/wallet_api')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=30006, debug=True)
    # # 启用多线程支持
    # app.run(
    #     host='0.0.0.0',
    #     port=30006,
    #     debug=True,
    #     threaded=True,
    #     processes=1
    # )