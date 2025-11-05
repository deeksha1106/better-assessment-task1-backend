from dataclasses import asdict
from typing import Optional

from flask import jsonify, request
from flask.typing import ResponseReturnValue
from flask.views import MethodView

from modules.application.common.constants import DEFAULT_PAGINATION_PARAMS
from modules.application.common.types import PaginationParams
from modules.authentication.rest_api.access_auth_middleware import access_auth_middleware
from modules.comment.errors import CommentBadRequestError
from modules.comment.comment_service import CommentService
from modules.comment.types import (
    CreateCommentParams,
    DeleteCommentParams,
    GetCommentParams,
    UpdateCommentParams,
)


class CommentView(MethodView):
    @access_auth_middleware
    def post(self, task_id: str) -> ResponseReturnValue:
        request_data = request.get_json()

        if request_data is None:
            raise CommentBadRequestError("Request body is required")

        if not request_data.get("comment"):
            raise CommentBadRequestError("Comment is required")

        create_comment_params = CreateCommentParams(
            task_id=task_id, comment=request_data["comment"]
        )

        created_comment = CommentService.create_comment(params=create_comment_params)
        comment_dict = asdict(created_comment)

        return jsonify(comment_dict), 201

    @access_auth_middleware
    def get(self, task_id: str, comment_id: str) -> ResponseReturnValue:
        comment_params = GetCommentParams(task_id=task_id, comment_id=comment_id)
        comment = CommentService.get_comment(params=comment_params)
        comment_dict = asdict(comment)
        return jsonify(comment_dict), 200

    @access_auth_middleware
    def patch(self, task_id: str, comment_id: str) -> ResponseReturnValue:
        request_data = request.get_json()

        if request_data is None:
            raise CommentBadRequestError("Request body is required")

        if not request_data.get("comment"):
            raise CommentBadRequestError("Comment is required")

        update_comment_params = UpdateCommentParams(
            task_id=task_id, comment_id=comment_id, comment=request_data["comment"]
        )

        updated_comment = CommentService.update_comment(params=update_comment_params)
        comment_dict = asdict(updated_comment)

        return jsonify(comment_dict), 200

    @access_auth_middleware
    def delete(self, task_id: str, comment_id: str) -> ResponseReturnValue:
        delete_params = DeleteCommentParams(task_id=task_id, comment_id=comment_id)

        CommentService.delete_comment(params=delete_params)

        return "", 204
