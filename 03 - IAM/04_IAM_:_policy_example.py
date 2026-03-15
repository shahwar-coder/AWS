# Example IAM Policy (JSON)

{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "ec2:Describe*",
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "cloudwatch:ListMetrics",
        "cloudwatch:GetMetricStatistics"
      ],
      "Resource": "*"
    }
  ]
}

# Meaning of the IAM Policy Example
'''
Version
Specifies the version of the policy language used.
Example: "2012-10-17" (current AWS policy version).

Statement
Contains one or more permission rules.

Effect
Defines whether the action is allowed or denied.
Example: "Allow" means the action is permitted.

Action
Specifies the AWS operations that are allowed.
Examples:
- "ec2:Describe*" → allows viewing EC2 information.
- "cloudwatch:ListMetrics" → allows listing CloudWatch metrics.
- "cloudwatch:GetMetricStatistics" → allows viewing metric data.

Resource
Specifies which resources the permission applies to.
Example: "*" means the rule applies to all resources.

Summary
This policy allows a user to view EC2 details and access
CloudWatch metrics across all resources, but does not allow
creating, modifying, or deleting resources.
'''