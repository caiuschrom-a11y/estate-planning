"""estate-planning CLI."""

from __future__ import annotations

import click

from .checklist import CONTEXT_FLAGS_PROMPTS, checklist_for


@click.group()
def cli() -> None:
    """Estate-planning checklist generator."""


@cli.command()
@click.option("--state", required=True)
@click.option("--has-minor-children", is_flag=True, default=False)
@click.option("--has-business-interests", is_flag=True, default=False)
@click.option("--multi-state-real-estate", is_flag=True, default=False)
@click.option("--estate-value-usd", type=int, default=500000, show_default=True)
def list_docs(state: str, has_minor_children: bool, has_business_interests: bool,
               multi_state_real_estate: bool, estate_value_usd: int) -> None:
    """Generate a personalized checklist."""
    docs = checklist_for(
        state=state, has_minor_children=has_minor_children,
        has_business_interests=has_business_interests,
        has_real_estate_in_multiple_states=multi_state_real_estate,
        estate_value_usd=estate_value_usd,
    )
    click.echo(f"# Estate-planning checklist — {state}\n")
    click.echo("⚠️  NOT legal advice. Use this with a licensed estate-planning attorney.\n")
    for d in docs:
        click.echo(f"## {d.name}")
        click.echo(d.description)
        click.echo(f"Witnesses: {d.required_witnesses}, Notarization: {'yes' if d.notarization_required else 'no'}")
        if d.state_specific_notes:
            click.echo(f"State note: {d.state_specific_notes}")
        click.echo()
    click.echo("## Self-check questions")
    for q in CONTEXT_FLAGS_PROMPTS:
        click.echo(f"- [ ] {q}")


if __name__ == "__main__":
    cli()
