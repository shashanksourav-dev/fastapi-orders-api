CREATE EXTENSION IF NOT EXISTS pgcrypto;

DROP TABLE IF EXISTS public.orders;

CREATE TABLE public.orders (
    order_id        UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    order_number    VARCHAR(50)     UNIQUE NOT NULL,
    customer_name   VARCHAR(200)    NOT NULL,
    customer_email  VARCHAR(255)    NOT NULL,
    status          VARCHAR(30)     NOT NULL DEFAULT 'pending',
    total_amount    NUMERIC(10, 2)  NOT NULL CHECK (total_amount > 0),
    quantity        INTEGER         NOT NULL DEFAULT 1 CHECK (quantity >= 1),
    metadata        JSONB           NOT NULL DEFAULT '{}'::jsonb,
    tags            TEXT[]          NOT NULL DEFAULT ARRAY[]::text[],
    created_at      TIMESTAMPTZ     NOT NULL DEFAULT clock_timestamp(),
    updated_at      TIMESTAMPTZ     NOT NULL DEFAULT clock_timestamp()
);

CREATE INDEX idx_orders_status ON public.orders (status);
CREATE INDEX idx_orders_created_at ON public.orders (created_at DESC);

INSERT INTO public.orders (
    order_number,
    customer_name,
    customer_email,
    status,
    total_amount,
    quantity,
    metadata,
    tags
)
VALUES
    (
        'ORD-2026-101',
        'Aarav Sharma',
        'aarav.sharma@example.com',
        'pending',
        250.00,
        1,
        '{"channel": "web", "payment_method": "upi"}'::jsonb,
        ARRAY['new', 'priority']::text[]
    ),
    (
        'ORD-2026-102',
        'Priya Nair',
        'priya.nair@example.com',
        'confirmed',
        799.50,
        2,
        '{"channel": "mobile", "gift_wrap": true}'::jsonb,
        ARRAY['repeat-customer']::text[]
    )
ON CONFLICT (order_number) DO NOTHING;