"""initial schema

Revision ID: 0001
Revises: 
Create Date: 2026-03-14
"""
from alembic import op
import sqlalchemy as sa

revision = '0001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table('companies',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('ticker', sa.String(length=32), nullable=False),
        sa.Column('sector', sa.String(length=255), nullable=True),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('website', sa.String(length=512), nullable=True),
        sa.Column('is_tracked', sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column('added_at', sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index(op.f('ix_companies_ticker'), 'companies', ['ticker'], unique=True)
    op.create_table('daily_digests',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('date', sa.Date(), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('generated_at', sa.DateTime(timezone=True), nullable=False),
        sa.Column('sent', sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table('news_items',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('company_id', sa.Integer(), sa.ForeignKey('companies.id'), nullable=False),
        sa.Column('title', sa.String(length=512), nullable=False),
        sa.Column('source', sa.String(length=255), nullable=False),
        sa.Column('url', sa.String(length=1024), nullable=False),
        sa.Column('published_at', sa.DateTime(timezone=True), nullable=False),
        sa.Column('summary', sa.Text(), nullable=True),
        sa.Column('sentiment', sa.String(length=32), nullable=False),
        sa.Column('relevance_score', sa.Float(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index(op.f('ix_news_items_company_id'), 'news_items', ['company_id'], unique=False)
    op.create_table('sec_filings',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('company_id', sa.Integer(), sa.ForeignKey('companies.id'), nullable=False),
        sa.Column('filing_type', sa.String(length=64), nullable=False),
        sa.Column('filed_at', sa.Date(), nullable=False),
        sa.Column('url', sa.String(length=1024), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index(op.f('ix_sec_filings_company_id'), 'sec_filings', ['company_id'], unique=False)
    op.create_table('clinical_trials',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('company_id', sa.Integer(), sa.ForeignKey('companies.id'), nullable=False),
        sa.Column('trial_id', sa.String(length=64), nullable=False),
        sa.Column('title', sa.String(length=512), nullable=False),
        sa.Column('phase', sa.String(length=128), nullable=True),
        sa.Column('status', sa.String(length=255), nullable=True),
        sa.Column('condition', sa.Text(), nullable=True),
        sa.Column('last_updated', sa.Date(), nullable=True),
        sa.Column('url', sa.String(length=1024), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index(op.f('ix_clinical_trials_company_id'), 'clinical_trials', ['company_id'], unique=False)
    op.create_index(op.f('ix_clinical_trials_trial_id'), 'clinical_trials', ['trial_id'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_clinical_trials_trial_id'), table_name='clinical_trials')
    op.drop_index(op.f('ix_clinical_trials_company_id'), table_name='clinical_trials')
    op.drop_table('clinical_trials')
    op.drop_index(op.f('ix_sec_filings_company_id'), table_name='sec_filings')
    op.drop_table('sec_filings')
    op.drop_index(op.f('ix_news_items_company_id'), table_name='news_items')
    op.drop_table('news_items')
    op.drop_table('daily_digests')
    op.drop_index(op.f('ix_companies_ticker'), table_name='companies')
    op.drop_table('companies')
