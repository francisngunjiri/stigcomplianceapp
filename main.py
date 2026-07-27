import click
from src.parser import STIGParser
from src.remediator import Remediator
from src.reporter import Reporter

@click.command()
@click.option('--file', '-f', default='samples/sample_stig.xml', help='Path to XCCDF STIG file')
@click.option('--output', '-o', default='poam_export.csv', help='Output POA&M File Path')
def run(file, output):
    """Automated DISA STIG Compliance & Remediation Engine for ICS/OT"""
    click.echo("====================================================")
    click.echo("  DISA STIG Compliance & Remediation Engine (ICS/OT)")
    click.echo("====================================================")
    
    # 1. Parse STIG Benchmark
    click.echo(f"[*] Parsing STIG file: {file}...")
    parser = STIGParser(file)
    rules = parser.parse()
    click.echo(f"[+] Loaded {len(rules)} STIG rules.")

    # 2. Execute ICS-Safe Remediation Assessment
    click.echo("[*] Evaluating compliance posture & applying safe remediation policies...")
    remediator = Remediator(rules)
    results = remediator.apply_remediations(dry_run=True)

    # 3. Export RMF / eMASS POA&M Artifact
    click.echo("[*] Exporting POA&M compliance report...")
    Reporter.export_csv(results, output)
    click.echo("[+] Audit pipeline completed successfully!")

if __name__ == '__main__':
    run()