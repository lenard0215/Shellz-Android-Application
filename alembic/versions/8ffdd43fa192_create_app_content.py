"""create App Content

Revision ID: 8ffdd43fa192
Revises: b54ec59e2f80
Create Date: 2026-12-30 14:39:01.420271

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8ffdd43fa192'
down_revision: Union[str, Sequence[str], None] = 'b54ec59e2f80'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('app_contents', sa.Column('appcontent_id', sa.Integer, primary_key=True, nullable=False),
                                   sa.Column('content_type', sa.String, nullable=False),
                                   sa.Column('username', sa.String, nullable=False),
                                   sa.Column('profile_pic', sa.String, nullable= False),
                                   sa.Column('contentImageDescription', sa.String, nullable=False),
                                   sa.Column('contentVideoDescription', sa.String, nullable=False),
                                   sa.Column('contentVideo',sa.String, nullable=False),
                                   sa.Column('contentImage', sa.String, nullable=False),
                                   sa.Column('contentRowImages', sa.ARRAY(sa.JSON), nullable=False),
                                   sa.Column('contentGridImages', sa.ARRAY(sa.JSON), nullable=False),
                                   sa.Column('contentRowVideos', sa.ARRAY(sa.JSON), nullable=False),
                                   sa.Column('contentGridVideos', sa.ARRAY(sa.JSON), nullable=False),
                                   sa.Column('created_at', sa.Integer, nullable=False))
    pass


def downgrade() -> None:
    op.execute('DROP TABLE IF EXISTS app_contents CASCADE')
    pass
