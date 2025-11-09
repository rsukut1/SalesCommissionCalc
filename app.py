import flet as ft

# --- Import our commission logic ---
def calculate_commission(
    sales_amount: float,
    product_type: str,
    region: str,
    tier: str,
    include_bonus: bool = False
) -> dict:
    """Calculate total commission based on sales amount, product type, region, and sales tier."""
    base_rates = {"Software": 0.07, "Hardware": 0.05, "Service": 0.06}
    tier_multipliers = {"Standard": 1.00, "Silver": 1.05, "Gold": 1.10, "Platinum": 1.20}
    region_multipliers = {"North": 1.00, "South": 1.05, "East": 1.10, "West": 0.95}
    flat_bonus = 200.00 if include_bonus else 0.00

    product_rate = base_rates.get(product_type, 0.05)
    tier_multiplier = tier_multipliers.get(tier, 1.00)
    region_multiplier = region_multipliers.get(region, 1.00)

    base_commission = sales_amount * product_rate
    adjusted_commission = base_commission * tier_multiplier * region_multiplier
    total_commission = adjusted_commission + flat_bonus

    return {
        "base_commission": round(base_commission, 2),
        "bonus": round(flat_bonus, 2),
        "total_commission": round(total_commission, 2)
    }

# --- Flet UI ---
def main(page: ft.Page):
    page.title = "Sales Commission Calculator"
    page.theme_mode = "light"
    page.horizontal_alignment = "center"
    page.vertical_alignment = "center"

    # --- Input Controls ---
    sales_input = ft.TextField(label="Sales Amount ($)", width=250)
    product_dropdown = ft.Dropdown(
        label="Product Type",
        options=[
            ft.dropdown.Option("Software"),
            ft.dropdown.Option("Hardware"),
            ft.dropdown.Option("Service"),
        ],
        width=250,
    )
    region_dropdown = ft.Dropdown(
        label="Region",
        options=[
            ft.dropdown.Option("North"),
            ft.dropdown.Option("South"),
            ft.dropdown.Option("East"),
            ft.dropdown.Option("West"),
        ],
        width=250,
    )
    tier_dropdown = ft.Dropdown(
        label="Sales Tier",
        options=[
            ft.dropdown.Option("Standard"),
            ft.dropdown.Option("Silver"),
            ft.dropdown.Option("Gold"),
            ft.dropdown.Option("Platinum"),
        ],
        width=250,
    )

    # --- Bonus Switch (centered) ---
    bonus_switch_row = ft.Row(
        [ft.Switch(label="Include Bonus?", value=False)],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=0
    )

    # --- Advanced Options ---
    advanced_toggle_row = ft.Row(
        [
            ft.Checkbox(value=False),
            ft.Text("Show Advanced Options", size=12)
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=5
    )

    custom_rate_input = ft.TextField(label="Custom Commission Rate (%)", width=250, value="")
    custom_bonus_input = ft.TextField(label="Custom Flat Bonus ($)", width=250, value="")

    # --- Styled container for advanced options ---
    advanced_options_container = ft.Container(
        content=ft.Column(
            [custom_rate_input, custom_bonus_input],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        visible=False,
        padding=15,
        border_radius=10,
        bgcolor="#e8f0fe",
        expand=False,
    )

    # --- Toggle advanced options ---
    def toggle_advanced(e):
        advanced_options_container.visible = advanced_toggle_row.controls[0].value
        if not advanced_options_container.visible:
            custom_rate_input.value = ""
            custom_bonus_input.value = ""
        page.update()

    advanced_toggle_row.controls[0].on_change = toggle_advanced

    # --- Output Texts ---
    base_text = ft.Text("", size=16)
    bonus_text = ft.Text("", size=16)
    total_text = ft.Text("", weight="bold", size=18)

    # --- Function to handle calculation ---
    def calculate_click(e):
        try:
            sales = float(sales_input.value)
            product = product_dropdown.value
            region = region_dropdown.value
            tier = tier_dropdown.value
            bonus = bonus_switch_row.controls[0].value

            if not all([sales, product, region, tier]):
                total_text.value = "⚠️ Please complete all fields."
                page.update()
                return

            result = calculate_commission(
                sales_amount=sales,
                product_type=product,
                region=region,
                tier=tier,
                include_bonus=bonus
            )

            # --- Override with advanced options if visible ---
            if advanced_options_container.visible:
                if custom_rate_input.value:
                    try:
                        custom_rate = float(custom_rate_input.value)/100
                        result["base_commission"] = round(sales * custom_rate, 2)
                    except ValueError:
                        total_text.value = "⚠️ Custom rate must be a number."
                        page.update()
                        return
                if custom_bonus_input.value:
                    try:
                        custom_bonus = float(custom_bonus_input.value)
                        result["bonus"] = round(custom_bonus, 2)
                    except ValueError:
                        total_text.value = "⚠️ Custom bonus must be a number."
                        page.update()
                        return
                result["total_commission"] = result["base_commission"] + result["bonus"]

            # --- Display results with 2 decimal places ---
            base_text.value = f"Base Commission: ${result['base_commission']:.2f}"
            bonus_text.value = f"Bonus: ${result['bonus']:.2f}"
            total_text.value = f"💰 Total Commission: ${result['total_commission']:.2f}"

            page.update()
        except ValueError:
            total_text.value = "⚠️ Please enter valid numbers."
            page.update()

    # --- Calculate Button ---
    calc_button = ft.ElevatedButton(
        text="Calculate Commission",
        on_click=calculate_click,
        width=250,
    )

    # --- Layout with fixed-width container ---
    page.add(
        ft.Column(
            [
                ft.Container(
                    ft.Column(
                        [
                            ft.Text("Sales Commission Calculator", size=22, weight="bold"),
                            ft.Text(
                                "Quickly estimate commissions based on sales and tiered rates.",
                                size=14,
                            ),
                            sales_input,
                            product_dropdown,
                            region_dropdown,
                            tier_dropdown,
                            bonus_switch_row,
                            advanced_toggle_row,
                            advanced_options_container,
                            calc_button,
                            ft.Divider(),
                            base_text,
                            bonus_text,
                            total_text,
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                    ),
                    width=500,
                    padding=20,
                    border_radius=10,
                    bgcolor="#f0f0f0",
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

# --- Run the Flet app ---
ft.app(target=main)
